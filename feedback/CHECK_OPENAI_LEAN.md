# What the Lean theorem `cosmicCensorship` says (check of the formal statement, 2027-01-01)

**Link to WCC/SCC:** a campaign run (`feedback/M1_ATTACK.md`, Section 1) reports that the preprints "Vacuum gravitational collapse I-VI" (repository openai/math, commit a2bbc6fd79, family 390) claim that weak and strong cosmic censorship fail on a nonempty open set of smooth vacuum data, and that the headline statement has a Lean proof. This file determines what the formal statement says.

**Result.** The formal statement is concrete. It is not an abstract model and not an implication from analytic hypotheses. Manifolds, Lorentz metrics, Ricci curvature, the constraint equations, Cauchy surfaces, and the maximal development are defined from Mathlib. The theorem has no hypothesis. I found no `axiom` and no `sorry` in the proof files. One third party reports that two kernels accepted the proof.
- **Strong censorship:** the statement is the negation of the smooth form, on an open set, in a weighted Sobolev topology.
- **Weak censorship:** the statement negates a per-ray completeness test (the form of Definition W′ of TOP_DOWN_4). It does not use a conformal boundary. It does not negate Christodoulou's 1999 criterion (Definition W). That step is only in the text of paper VI.

**Implication:** if the kernel check is right, then generic future inextendibility (T-S) is false as formulated for the weighted topology, and the per-direction form W′ of weak censorship fails on an open set. For Definition W the campaign still depends on a paper proof. The campaign must treat both target theorems as refuted or close to refuted, until an error is found.

**Verdict: bad** for the two conjectures and for the campaign's target theorems. **Good** for the reliability of the claim: the usual defects of such formalizations (assumed analysis, empty definitions) were not found.

Marks: **READ IN SOURCE** (file and line), **INFERRED** (my argument, no second reader), **NOT CHECKED**, **REPORTED** (third party). I built nothing and ran no Lean.

File names: [CC] = `lean/ComparatorChallenges/CosmicCensorship.lean`; [CHB] = `CauchyHorizonBranching.lean`, [SNS] = `StableNakedSingularities.lean`, [BH] = `BlackHoleFormation.lean`, all in the same folder. `VC/` = `lean/OAI/MathematicalPhysics/VacuumCollapse/`.

---

## 1. Files, size, versions

| item | value | mark |
|---|---|---|
| full commit | a2bbc6fd79ca59f967fa6599169d1e688ca75185, merged 2026-12-31 | READ (GitHub API) |
| Lean | v4.34.1 (`lean/lean-toolchain`) | READ |
| Mathlib | d13f23b723b8a846827a245b89c10fc7d3f11612 (`lean/lake-manifest.json`) | READ |
| family folder `VC/` | 19,521 files, 395 MB of source, 9.77 million lines | counted |
| subfolders | SmoothBranching 11,973 files; StableAttractors 4,652; BlackHoleFormation 1,331; Stabilization 1,279; LightFocusing 155; NullInfinity 51; CosmicCensorship 5; others small | counted |
| import closure of the headline module | 4,295 modules, 2.41 million lines, 100 MB. All are in `VC/`. Outside it, only Mathlib and Lean core are imported | computed from the import lines |
| statement file [CC] | 737 lines, imports only Mathlib | READ |
| project's own review field | `review: status: unchecked`, `automation: agent` (`lean/formalization.yaml`, end of the file, line 2812) | READ |

The main proof file is `VC/CosmicCensorship/CosmicCensorship.lean` (84 lines). It derives the theorem from `programmableVisibility` (`VC/SmoothBranching/Proof.lean`, line 60), which has no hypotheses. READ.

There are two kinds of file. The statement file [CC] ends with `sorry` by design (line 735). It is the reference statement for the tool Comparator. The proof file has the same theorem with a proof. Comparator checks that both statements agree.

---

## 2. The formal statement

[CC], lines 730 to 734, quoted:

```lean
theorem cosmicCensorship :
    ∀ᶠ j : ℕ in atTop, ∃ u, WideOpen j u ∧ u.Nonempty ∧
      ∀ d ∈ u, HasDev (fun _ g M σ =>
        g.PastComplete M ∧ (∀ x ∈ M, g.Seen M x) ∧ FiniteArrival g M ∧
        (∀ massive, Singular g M massive) ∧ SmoothExtension g M σ) d
```

### 2.1 The definitions, down to Mathlib

All lines are in [CC]; I read the file in full.

| notion | lines | formal content | assessment (INFERRED) |
|---|---|---|---|
| manifold `Mfd` | 32 to 40 | Hausdorff, second countable space with charts to ℝⁿ and C¹ transitions. Higher smoothness is required on the region in use (`Regular`, 368) | standard |
| curvature | 191 to 232 | Christoffel symbols, Riemann, and Ricci from `fderiv` in charts | standard formulas; I checked indices and signs |
| vacuum data | 104 to 116, 245 to 283 | pairs (h,k) on all of ℝ³, smooth, h positive definite, k symmetric, Hamiltonian and momentum constraint = 0 | standard |
| Lorentz metric with time orientation | 139 to 157, 341 to 379 | signature (−,+,+,+) and a set of future timelike vectors, continuous on the region | standard |
| vacuum spacetime | 398 to 402 | C^k metric, Ricci = 0 on an open connected region | standard |
| causal curve | 413 to 420 | continuous curve along which every local function with nonnegative derivative on future causal vectors does not decrease | equivalent to the usual continuous causal curves. Constant curves are included, and this does no harm |
| Cauchy surface | 442 to 459 | acausal set that meets every inextendible causal curve | standard |
| development `DevAt` | 503 to 511 | vacuum region, spacelike embedding of ℝ³ with data (h,k), image is a Cauchy surface | standard |
| maximal development `MG` | 513 to 516 | smooth development into which **every** C⁴⁰ development of the same data embeds isometrically, with the data slice fixed | the usual universal property. It is stronger than maximality among smooth developments |
| `HasDev` | 524 to 526 | there **exists** a maximal development of d with the stated properties | existence is a part of the conclusion, not a hypothesis |
| topology `WideOpen j` | 304 to 335 | relative openness in the smooth vacuum data, in a norm of type H^j_{−1/2} × H^{j−1}_{−3/2} | h−δ = o(r^{−1/2}) and k = o(r^{−3/2}) in the square-summable sense; contains all data with h−δ = O(r^{−1}), k = O(r^{−2}) with derivatives |
| past complete | 600 to 615 | every causal geodesic is complete to the past | standard |
| `Seen` | 657 to 659 | x can reach by a timelike curve the start of a future complete null geodesic | a substitute for "visible from null infinity"; it does not name null infinity |
| `FiniteArrival` | 702 to 708 | see 2.2 | a substitute for "null infinity is incomplete" |
| `Singular` | 712 to 717 | a null geodesic and a unit timelike geodesic with finite affine end, along which t²·\|Kretschmann\| is unbounded | real curvature blowup; the contraction (631 to 648) is the full Kretschmann scalar |
| `SmoothExtension` | 721 to 724 | a strictly larger connected region S with a smooth, strongly causal vacuum metric; M is a past set in S; M is the domain of dependence of the slice; the future Cauchy horizon is nonempty and equals S∩∂M | the usual notion of a smooth extension through a Cauchy horizon. The equation holds beyond the horizon |

### 2.2 The weak censorship part

`FiniteArrival` says: take **any** future complete null geodesic p, and any future null field W that is parallel along p and transverse to it. Launch a null geodesic with velocity W(t) at each p(t). Then the remaining affine length is finite for late t, and it has a finite limit as t → ∞.

- The test requires these lengths to tend to infinity if null infinity is complete. This is the definition of Shlapentokh-Rothman, as quoted in paper I, and it is Definition W′ in TOP_DOWN_4 1.2.
- *Check against known cases* (INFERRED). In Minkowski space the lengths are infinite, so `FiniteArrival` is false. In Schwarzschild each incoming radial ray has finite length, but the length grows like r, so there is no finite limit. `FiniteArrival` is false there too. So a black hole with complete null infinity is not counted as a failure.
- The condition is not empty: `Seen` holds for every event of the nonempty region M, so complete null geodesics exist.
- So on u the limit in W′, and also the limsup in W″, is finite along every complete generator of an early outgoing cone (INFERRED). The headline theorem does not assert that every generator of such a cone is complete.

### 2.3 Are there hidden assumptions?

| search in the 4,295 modules (comments and strings removed) | result |
|---|---|
| `sorry`, `sorryAx` | 0 |
| `axiom` | 0 |
| `native_decide`, `ofReduceBool`, `trustCompiler`, `bv_decide` | 0 |
| `unsafe`, `implemented_by`, `extern` | 0 |
| options that skip the kernel, `addDeclWithoutChecking` | 0 |
| `admit` | 53 matches; all are names of lemmas or fields, not the tactic |
| `opaque` | 13. Each has a body, or is an inhabitant of a stated type (for example `{m // m = n}`). `opaque` with a value adds no axiom |
| theorem hypotheses | none |
| structure fields that assert unproved analysis | none in the statement. `Cauchy`, `MG`, and the others occur in the **conclusion** only |
| `Prop`-valued classes (`PathTheory`, `CBG`, `MaximalAPI`, and others) | used inside the proof as interfaces between files. The final theorem has no such argument, so each one is discharged by an instance. A custom elaborator (`assembled%`) inserts them; the kernel checks the resulting term |

- **Maximal development.** `VC/SmoothBranching/Cau/Maximal/CausalMaximalExistence.lean`, lines 573 and 617, proves that every development has a maximal one (`exists_mg`). It uses interface classes that other files discharge. I read the end of this file, not the whole chain. So existence is proved and not assumed.
- **`#print axioms`.** From the sources I expect only `propext`, `Classical.choice`, and `Quot.sound`. This is INFERRED. The third-party run confirms it in the sense of Section 4, since Comparator rejects any other axiom.
- **Limit of this search.** It is a text search. It does not replace a kernel run. I did not review the mathematics of the 2.41 million lines.
- **Mathlib is not patched.** The project patches 27 other dependencies. By the third party's audit the Mathlib checkout has no difference to its pinned version (REPORTED). The headline closure imports none of the patched packages (computed).

*Comparison of style.* The campaign's Lean theorems (`lean/INDEX.md`) are stated over abstract structures, with the gravity facts as hypotheses. This theorem is of the other kind: spacetimes are constructed, and the analysis is in the proof.

---

## 3. Classification and the gap

**It is type (a) of the task,** with one change: "incomplete null infinity" is replaced by the per-ray test 2.2. Both failures hold for the same data, so the statement has "and", not "or".

What stands between the formal statement and "the conjectures are false in the standard formulation":

1. **Strong censorship, smooth class: no real gap.** Every datum in u has a maximal development with a smooth vacuum extension. A smooth extension is also an extension in each weaker class (C⁰, Lipschitz, class X of TOP_DOWN_4 1.7). So generic inextendibility fails in the weighted topology for all these classes.
2. **Topology.** The set is open for the slow-decay norm in 2.1, for each large j. Its intersection with the campaign space 𝒟 (h−h₀ = O(r^{−1}), k = O(r^{−2})) is open in 𝒟, since that topology is finer (INFERRED).
   - The headline theorem does not say that this intersection is nonempty.
   - The companion theorem `fullyVisibleBranching` ([CHB] 1723 to 1729) does. Its set contains data with h = (1+2m/r)δ + O(r^{−1.6}), k = O(r^{−2.6}), with all derivatives ([CHB] 1692 to 1698, 1703 to 1717).
   - Given that theorem, the set of extendible data is not meagre in 𝒟 if 𝒟 is a Baire space, and the conclusion of T-S is false (INFERRED).
   - Data with an exact Kerr or Schwarzschild end (the space X_R): I found no formal statement. Paper VI claims it in the text (from M1_ATTACK 1.2).
3. **Weak censorship, conformal form.** The headline has no conformal boundary. The companion theorem has one. `LastCut` ([CHB] 1597 to 1622) requires an explicit conformal completion, a round frame, and a finite last Bondi time in every direction. It also requires that every complete null ray ends on this boundary.
4. **Weak censorship, 1999 criterion (Definition W).** This is **not** in the formal statement.
   - Definition W needs, for each domain B, a generator with short length, **uniformly in B**. `FiniteArrival` is a limit for one ray and one parallel field, without uniformity.
   - Paper I says this itself: the limit "does not settle this criterion" (`build/main.tex`, lines 468 to 479; READ).
   - Paper VI, Corollary "Meeting and length tests" (`build/main.tex`, lines 7460 to 7472; READ, statement only), claims the failure for the data of its Theorem 10.1. A text search of all Lean files of the family for this criterion found nothing. So this step rests on text, and it is about the set of paper VI, not about u.
5. **"Generic".** The formal statement gives an open set. So the good data are not dense in this topology, and "generic" fails in each usual sense there. It gives no information for a class of data that does not meet u.

---

## 4. The third-party kernel check

Repository `DigitalMeatbag/cosmic-censorship-validation`, last push 2027-01-01. I read its README, its report, its results file, the last part of its log, and its dependency audit. REPORTED:

| item | value |
|---|---|
| commit checked | a2bbc6fd79ca59f967fa6599169d1e688ca75185 |
| theorem checked | only `OAI.MathematicalPhysics.VacuumCollapse.CosmicCensorship.cosmicCensorship`. No other statement of the family |
| method | Comparator v4.34.0: compares the statement file with the proof, checks the axioms, then replays the exported proof |
| kernels | Lean default kernel and Nanoda 0.4.33: both "accepted", exit code 0 |
| axioms | no list is printed. The permitted list is `propext`, `Quot.sound`, `Classical.choice`. A control proof with another axiom was rejected |
| run | one run, 2027-01-01, 04:07 to 05:24 UTC, 13,218 build jobs, 77 minutes |
| source closure | 4,295 modules, about 2.41 million lines. This agrees with my own count |

- The report states that it is not a review of the definitions (`semantic_audit: false`) and not a mathematical review.
- The statement file was not hashed in the run. The hash was added later from GitHub. My download has the same SHA-256 (f2c0662b…7807), so the statement that I read is the published one.
- Both kernels use the same exporter. The run was done with help from an AI system made by the publisher of the proof. I found no second run by another party.
- Other repositories: `reka777-tech/openai-math-audit` covers a snapshot of 2026-12-15, before family 390. `FLORN-AI/openai-lean-time-bound` checks one local estimate of paper I, Section 2.1, and says that this does not establish the global claims. `mathvet/mathvet` has no entry for this family in its README. A GitHub issue search in openai/math for "censorship" gave 0 results.

---

## 5. The earlier entry, LIT.md Section 7.4

**Section 7.4 is not an earlier result of this family.** It is a **candidate theorem** of the campaign: an open set of one-ended vacuum data **with** complete null infinity, a black hole, and local strong censorship. LIT.md lists it as open. The related preprints there are family 264 (near two-ended Kerr). LIT.md says that family 264 has no Lean files, and I found no Kerr entry for it in `lean/formalization.yaml`.

- *Compatible?* Yes. "There is an open set where censorship holds" and "there is another open set where it fails" do not contradict each other. Data near Minkowski space are the simplest example of the first kind. Both together would show that neither property is generic.
- *Formal statements near this.* [BH] `twoThresholds` (1232 to 1244) treats a line of incoming radiation pulses with strength b and thresholds B < C. For b < C the last Bondi time is finite in every direction. For b ≥ C it is infinite, so null infinity is complete, and for b > C the late part of the singular geodesics is in the black region. For B < b < C a black region exists, but null infinity ends at a finite time. This is a formal statement with both outcomes, in one family of spacetimes. It is stable under small Schwartz perturbations of the incoming radiation. It does not assert an open set of Cauchy data with complete null infinity.
- It does not assert strong censorship for the strong pulses.

Other formal statements of the family (READ, **not** covered by the third-party run):

| theorem | content beyond the headline |
|---|---|
| `fullyVisibleBranching` [CHB] 1723 | conformal null infinity with finite last cut; no trapped surface; a continuum of extensions; data with r^{−1} decay |
| `stableNakedSingularities` [SNS] 1478 | other open sets, in a topology that compares the masses and the remainders after mass subtraction in H^J_{−3/2}×H^{J−1}_{−5/2}; each contains smooth data of each positive ADM mass ([SNS] 893 to 902); finite last cut; extensions |
| `branchingThroughCreases` [CHB] 1753 | the slice is visible, but an open black region exists; extension through the whole horizon |

`fullyVisibleBranching` needs only four modules (882 lines) more than the headline. So a second Comparator run on `CauchyHorizonBranching.json` is the most useful next kernel check. It would cover points 2 and 3 of Section 3.

---

## 6. Verdict in plain words

**What the Lean proof establishes** (if the kernel run is right). There is a nonempty open set of smooth, asymptotically flat vacuum data on ℝ³. For each datum in it, the maximal development exists and is complete to the past. Every event can send a signal to a complete light ray, and there are finite geodesics with unbounded curvature. Light rays launched inward from far away have bounded lifetime. The spacetime continues smoothly, as a vacuum solution, through a Cauchy horizon.

**What it does not establish.**
- The failure of Christodoulou's 1999 criterion (Definition W).
- A conformal null infinity (this is in the companion theorem, without an outside kernel check).
- Data with an exact Kerr end.
- Anything about the correctness of the text of the papers, or about other matter models or topologies.

**Does it support "the conjectures are false in the standard formulation"?**
- *Strong censorship:* yes. The formal statement is a direct negation for open sets of data in a standard weighted topology. It needs no physical interpretation.
- *Weak censorship:* yes for the per-direction affine test, and, with the companion theorem, for the conformal form with finite Bondi time. For Definition W: only through the text of paper VI.

**Remaining risk, in order.**
1. One kernel run, by one party. An error in the run or in the exporter is possible, but it is not likely.
2. A defect in a definition that I did not see. I checked the definitions by reading, without a second reader. I found no defect that makes the statement empty or trivial.
3. No human expert review is known. The project marks its own review as "unchecked".

**Recommended for the campaign:** a second independent reading of the 737 lines of [CC] by a different reader, then a kernel run for `CauchyHorizonBranching.json` (about 48 GB of memory in the reported run). Work on T-W and T-S in the present formulation should wait for the decision on this point.

---

## 7. What I read

- **In full:** [CC]; its configuration file; `VC/CosmicCensorship/CosmicCensorship.lean`, `Cauchy.lean`, `Joint.lean`; `VC/CosmicCensorship.lean`; `VC/SmoothBranching/Programmed.lean`; `VC/Verification/Check.lean` and `CheckAxioms.lean`; `VC/BlackHoleFormation/Statement.lean`; `lean/docs/390.md`; the third-party report.
- **In part:** `VC/SmoothBranching/Proof.lean` (first 112 lines); `CausalMaximalExistence.lean` (declaration list and the end); [CHB] (last 330 lines), [SNS] (lines 680 to 1228 and the last 260), [BH] (last 260 lines); `lean/formalization.yaml`, `lakefile.lean`, `lake-manifest.json`, `CONTENTS.md`, `history.md` (searches); `build/main.tex` of papers I and VI (searches, and the two passages quoted above); in this project `M1_ATTACK.md` (Section 1), `TOP_DOWN_4.md` (Sections 1 and 2), `lean/INDEX.md`, and `LIT.md`.
- **Searched by script only:** all Lean files of `VC/`, streamed from the source archive without storage.
- **Not checked:** the mathematics of the proof modules, the papers' constructions, and any build. The preliminary definitions of [CHB], [SNS], and [BH] that are not quoted here were not unfolded to the end.

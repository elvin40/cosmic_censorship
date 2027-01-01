# Cosmic censorship: working repository

> **Note of 2027-01-01.** On 2026-12-31 the public repository `openai/math` released six preprints, "Vacuum gravitational collapse I–VI", with a Lean theorem `cosmicCensorship`. They claim a nonempty open set of smooth vacuum data on ℝ³ on which weak and strong cosmic censorship both fail. Our readings of the papers and of the formal statement are in `feedback/CHECK_OPENAI_COLLAPSE.md` and `feedback/CHECK_OPENAI_LEAN.md` (one AI reader each; nothing was built here; a third party reports a kernel check). Paper V of that release also claims an open set of vacuum data with an extendible development on every closed connected 3-manifold (Lean statement `multipleVacuumSingularities`; see `feedback/CLOSED_SCC_COUNTEREXAMPLE.md` and `feedback/CLOSED_SCC_HORIZONS.md`), so the strong conjecture for compact Cauchy surfaces is also claimed false. Work after this date takes the release as given and studies corrected statements (`feedback/CORRECTED_WCC_STATEMENTS.md`, `feedback/TRAPPED_COMPLETENESS.md`, `feedback/EXTERIOR_CENSORSHIP.md`, `feedback/LOW_REGULARITY_WCC.md`); all of it is unreviewed. If that result holds, the conclusions of the two conditional chains in this repository are false for vacuum, and at least one of their assumed statements is false. The chains remain valid as implications. The results on symmetric models, on the scalar-field model, and the Lean theorems on inextendibility do not depend on the conjectures.
>
> **Work in progress.** This repository changes daily. Statements, proofs, and file contents may be revised or withdrawn. Most reports have one AI author and no review; the level of support of each result is stated where it is listed. Neither conjecture is proved here.

**Status: working repository of an open research effort; no result here has been checked by a human expert unless stated; see Section 0 for what is machine-checked.** Everything here was written by AI systems
(Anthropic Claude models and, in `astra/`, an independent OpenAI model run) between 27 and 31 December 2026.
Neither the weak nor the strong cosmic censorship conjecture is proved here.

This file is the entry point. It lists what is claimed, at what level of support, and what is not claimed.

## 0. Current state (31 December 2026)

Read these two files first; they supersede Sections 2–4 below where they differ.

- `feedback/TOP_DOWN_4.md` (fourth version, self-contained, supersedes versions 2 and 3; its repaired definition of enclosed ends is not yet reviewed). Earlier: `feedback/TOP_DOWN_3.md` (third version; its Section 2.2 was reviewed and holds after repairs, see `feedback/REVIEW_TOWERS.md`: weak censorship under Christodoulou's definition then follows from three assumed statements, M1′, (C_σ) with σ ≥ 1, and M4; strong censorship from six; the table below still shows the count of version 2): the complete conditional proofs of weak and strong cosmic censorship, the assumed
  lemmas (M1–M11) in their weakest sufficient forms, what is closed with its exact scope, and a list of
  statements in earlier files that later results corrected or withdrew.
- `feedback/ESTABLISHED_2.md`: the ledger, second version, with three levels of support marked on every entry, a list of withdrawn statements, and standing rules. It supersedes `feedback/ESTABLISHED.md`, which is kept for the record.

Assumed statements (vacuum, generic smooth data, no symmetry), from `feedback/TOP_DOWN_4.md` and the reviews after it:

| conjecture and formulation | assumed statements |
|---|---|
| weak, Christodoulou's 1999 definition of complete null infinity | three: a null-infinity statement (M1′), one critical estimate along nested slices ((C_σ), σ ≥ 1), and a stability statement (M4′: every collapse whose tip is not enclosed by trapped surfaces is left by some nearby smooth data) |
| strong, continuous metric with L² connection | five listed, seven by parts: (C_σ), M4′, settling of black holes, rarity of extremal final states, and the remaining boundary pieces |

The implication from the three statements to weak censorship is machine-checked in abstract form (`lean/Towers`). The three statements together imply more than the conjecture, so their number is not a measure of distance to a proof. The stability statement has no method; its form in the spherically symmetric scalar-field model is also open and is written up in `feedback/OPEN_PROBLEM.md`.

State of the stability statement in the spherically symmetric scalar-field model (2027-01-01; entries in `feedback/ESTABLISHED_2.md`):

- Two criteria for a given limit set, each with one AI review: `feedback/TOPOLOGICAL_TOOLS.md` (Theorem A) and `feedback/DOMINATION.md` (Theorem 1). If a strictly invariant cone field for the linearized flow exists over the limit set, with one further condition, the smooth data that approach the set are meagre. The limit set need not be periodic. The existence of the cone field is open.
- For single echoing solutions the cone field has been checked numerically, without error bounds, by cones with two-sided bounds (`feedback/CONE_THEOREM.md`) and by quadratic cones computed from the background only (`feedback/PLATEAU_ASYMPTOTICS.md`, reviewed in `feedback/REVIEW_PLATEAU_ASYMPTOTICS.md`), on the echoing solutions 3 to 6. No growing mode is proved for any exact solution other than by the cited literature for the first one.
- No argument covers all long periods. Existence of the long-period solutions is open (`feedback/LONG_PERIOD_EXISTENCE.md`).
- Routes that were tested and do not give the cone field are listed in the ledger entry of that date.


Cases that can be stated as theorems today, with scope:

| case | support |
|---|---|
| generic vacuum T³ Gowdy data: no continuous extension, both directions | reviewed; new geometric core in Lean (`lean/Rigidity`) |
| open set of Einstein–scalar data on S³ without symmetry: no continuous extension | reviewed; same Lean core |
| extendible data given inside a rotating subextremal black hole, near timelike infinity, L² connection class: meagre | reviewed (`feedback/REVIEW_SLAB.md`) |
| the same for Cauchy data near subextremal Kerr with tails faster than r^{−3/2}, up to and including the bifurcation sphere in the two-ended case | reviewed (`feedback/REVIEW_BIFURCATION.md`, `feedback/REVIEW_FRAME_TRANSLATION.md`); conditional on arXiv:2609.40068 with its companions and on one remark of that preprint that it does not prove; this data space is meagre in the natural one |
| every Bianchi IX vacuum solution that is not locally rotationally symmetric, and every Bianchi VIII vacuum solution in Brehm's class Attract (arXiv:1606.08058): no extension with continuous metric, also for compact quotients | one derivation and one AI review (`feedback/MIXMASTER.md`, `feedback/REVIEW_MIXMASTER.md`); method of Li (hexagon:2612.05769, Theorem 10.3) with his horizon assumption replaced by homogeneity; inputs of Ringström, Brehm, and Galloway–Ling–Sbierski not re-proved |
| seven further classes with both time directions covered (scalar field on closed hyperbolic manifolds and near Bianchi IX; vacuum with Λ > 0 in high dimension; generic polarized T³ Gowdy) | one report and one review (`feedback/SCC_CASES.md`, `feedback/REVIEW_SCC_CASES.md`); cited stability theorems not re-proved |
| genericity equals density (Christodoulou's definition); an outer trapped surface hides what it encloses | reviewed |
| extremal black holes: area criterion (one final hole) | reviewed |
| compact Cauchy horizons: non-generic for smooth Ricci-flat extensions; absent for asymptotically flat data | not reviewed |
| homothetic vacuum vertices with two Killing fields, and the exact one-Killing-field family: hidden by trapped spheres | not reviewed (analytic bounds; interval-type computer proof) |
| Hölder-class weak censorship, spherical scalar field | reviewed |

No new generic case of weak censorship in vacuum without symmetry is closed. Lean checks abstract and algebraic
parts of the weak-censorship chain; the inextendibility theorems below are checked in full or up to named published inputs (`cd lean && lake build Flrw`; standard axioms only).

### Machine-checked theorems on inextendibility (added 31 December 2026)

Library `lean/Flrw` (build: `cd lean && lake build Flrw`; axioms: propext, Classical.choice, Quot.sound; no sorry). The theorems are proved in a local chart form of "continuous extension". The step from an extension as a manifold (connected, Hausdorff, C¹ atlas, continuous Lorentzian metric) to that form is also formalized (`Flrw.Gen.ManifoldExtension.exists_local`, `feedback/LEAN_MANIFOLD.md`): for the exact models on ℝⁿ no step remains outside Lean (for example `Flrw.Gen.kasner_manifoldExtension_iff`); for the torus cases one hypothesis on points at infinity remains.

| Lean theorem | statement | inputs outside Lean |
|---|---|---|
| `Flrw.no_local_extension` | flat FLRW, a = t^p, 0 < p < 1, n ≥ 2: no continuous extension (n = 1: an extension is constructed) | none |
| `Flrw.Gen.no_local_extension_kas` | −dt² + Σ t^{2pᵢ}dxᵢ², all pᵢ ∈ (0,1), n ≥ 2: no continuous extension | none |
| `Flrw.Gen.kasner_extension_iff` | a vacuum Kasner solution has a continuous extension exactly when it is flat | none |
| `Flrw.Gen.no_big_bang_point_generic_polarized_gowdy` | generic polarized T³ Gowdy: no point of a continuous extension is a limit of points with t → 0 | published asymptotic expansion (Ringström 2010, eqs. (30), (31), (35)); compared with the sources in `feedback/REVIEW_LEAN_GOWDY.md` |
| `Flrw.Gen.no_big_bang_point_generic_gowdy` | the same for generic T³ Gowdy with two polarizations, true and false spikes included | Ringström 2009 (Propositions 1–3, Theorem 2); compared with the sources in `feedback/REVIEW_LEAN_GOWDY_NP.md` |
| `Flrw.Gen.no_big_bang_point_U1_all'` | for every triple of nonflat vacuum Kasner exponents: polarized U(1)-symmetric CMC vacuum data on T³ = (ℝ/2πℤ)³ sufficiently close, in the norm of the cited theorem, to the Kasner data at t = 1 have a solution on (0,1] × T³ such that in every extension with continuous Lorentzian metric no point outside the solution is a limit of points with t → 0 | conditional on Theorem 6.6 of arXiv:2012.05888 with N₀ = 2 (entered as hypotheses); every Lean hypothesis compared with the source in `feedback/REVIEW_LEAN_U1.md` and `feedback/REVIEW_LEAN_U1_2.md` |

Prior work to cite with these: arXiv:2409.13799 (calls the FLRW question open), arXiv:2609.11979 (n = 3, p near 1/3), Miethke arXiv:2408.05257 (exact Kasner), hexagon:2612.08052 (implies the Gowdy statements away from v = ±1 and away from true spikes), Chruściel–Klinger arXiv:1801.06037, Galloway–Ling–Sbierski. Further concurrent work found on 31 December 2026: Tanaka hexagon:2612.08052 reports a Lean theorem for Kasner-like collars; Gunara arXiv:2607.14741v2 (Lemma 3.11) has the symmetry mechanism used in `Flrw.Gen.no_big_bang_point_U1_neg` (polarized U(1) vacuum near Kasner, conditional on Theorem 6.6 of arXiv:2012.05888; `feedback/REVIEW_LEAN_U1.md`); Li hexagon:2612.05769 (Theorem 10.3). No claim of a first machine-checked result is made. None of these theorems is a case of the conjectures for generic vacuum data without symmetry.

## 1. Levels of support used below

| level | meaning |
|---|---|
| Lean | A Lean 4 / Mathlib proof builds with only the axioms `propext`, `Classical.choice`, `Quot.sound`. |
| verified computation | Interval or exact-rational computation with explicit error bounds, by one program. |
| reviewed | A written proof that passed one independent review by a different model. |
| written | A written proof by one author, not reviewed. |
| conditional | A written proof that depends on a named unproved statement. |
| numerical | Floating-point evidence only. |

Every result also depends on the published or preprint theorems that it cites. Several of those are
unrefereed preprints, some of them AI-written. Each report names its inputs.

## 2. Results

### 2.1 Strong cosmic censorship (cosmological setting)

| result | file | level |
|---|---|---|
| For an open dense set of smooth vacuum T³ Gowdy data, the maximal development has no continuous Lorentzian extension in either time direction. Strengthens the C² statement of Ringström (Annals 2009). | `astra/ROUND5_GOWDY.md`, review `feedback/REVIEW_ASTRA_GOWDY.md` | reviewed |
| Einstein–scalar field on S³: every smooth constraint datum near one explicit datum, without symmetry, has a development with no continuous extension at either end. | `astra/ROUND4_DIAMOND.md`, `astra/ROUND4_VOLUME.md`, review `feedback/REVIEW_ASTRA_S3.md` | reviewed |
| One fixed scalar potential: every closed connected three-manifold carries an open set of data without symmetry with no continuous extension. | `astra/ROUND5_THIRD.md` | written |
| Reduction of the full vacuum conjecture to three statements on boundary pieces of hypothetical extensions. | `feedback/FULL_SCC_REDUCTION.md` | written |

Works that must be cited with these: Gunara arXiv:2609.11979; Speck arXiv:1709.06477; Yi-kun Li, Hexagon 2612.05769;
Chruściel–Klinger arXiv:1801.06037; Oude Groeniger–Petersen–Ringström arXiv:2309.11370; Galloway–Ling–Sbierski arXiv:1704.00353.

### 2.2 Weak cosmic censorship, spherically symmetric Einstein–massless scalar field

| result | file | level |
|---|---|---|
| At every first singular point of smooth data, the integrated blueshift on the past cone grows at least linearly, with a universal rate. | `feedback/GROWTH_A.md`, review `feedback/REVIEW_GROWTH_A.md` | reviewed |
| Naked data are meager in the closure of smooth functions in a Hölder class of small positive order. | same | reviewed |
| Exterior perturbations above the order κ/(1−κ) create no trapped sphere near the singular point (the border is sharp for exterior perturbations). | `feedback/TRANSFER_2P1.md` | written |
| The smooth self-similar interior with k² = 1/3 has positive blueshift and no growing perturbation other than a shift of the singular time. | `feedback/GROWTH_A.md`, `feedback/GROWTH_B.md` | reviewed (two independent derivations) |
| Fourth-order positivity and the ray-mean inequality at fourth order, for small data, from the field equations. | `lean/Certificates/` | Lean |
| The first echoing (Choptuik) solution has no axial mode with multiplier ≥ 1, for every angular number ≥ 2. | `feedback/MODES.md` | verified computation |
| Existence of a second echoing solution; enclosure of the growing mode of the first. | `feedback/RIGOR.md` | verified computation |

The smooth generic case is **open**. Its first open case is: no smooth naked echoing solution of the scalar field is
stable (`feedback/PARITY.md`, `feedback/AMPLITUDE.md`, `feedback/CENTRAL_K.md`, `feedback/STABLE_NAKED.md`,
`feedback/INDEX_FORMULA.md`). The scheme "linear blueshift at every singular point implies genericity" is due to
Cicortas (arXiv:2605.19143, 2+1 dimensions).

### 2.3 Without symmetry

| result | file | level |
|---|---|---|
| Stable Lipschitz graph of finite codimension near the first echoing solution; thinness of the corresponding data. | `feedback/INTERIOR_PROOF_V3.md`, `feedback/NEXT_INTERIOR.md`; abstract skeleton in `lean/Interior/`, `lean/Spectral/`, `lean/Assemble/` | reviewed in part; analytic estimates are hypotheses in Lean |
| Λ > 0: large spherical collapse converges to Schwarzschild–de Sitter; an open set of collapse data without symmetry. | `feedback/BH_SCALAR_V3.md` (answers `feedback/REVIEW_BH_SCALAR_V2_ASTRA.md`) | written; the revision is not reviewed |
| Λ = 0: stability of Kerr with a small scalar field; neighborhoods of spherical collapse data. | `feedback/BH_SCALAR_FLAT_V3.md` | conditional on its Statement 2.6 and on two unrefereed preprints |
| Scale-invariant extension criterion in vacuum, from the bounded L² curvature theorem. | `feedback/EPS_REGULARITY.md` | written |
| "One trapped surface implies complete null infinity" is false without symmetry; a conditional replacement. | `feedback/TRAPPED_TO_SCRI.md` | written |
| Four statements that together imply weak cosmic censorship in vacuum; genericity is equivalent to density. | `feedback/FULL_WCC_REDUCTION.md` | written |

### 2.4 Reductions of the full conjectures (vacuum, no symmetry)

None of these proves a case of either conjecture. They state exactly what remains.

| result | file | level |
|---|---|---|
| Weak censorship (Christodoulou's 1999 definition of completeness): genericity is equivalent to density; an outer trapped surface hides what it encloses; two statements imply the conjecture. | `feedback/FULL_WCC_REDUCTION.md`, review `feedback/REVIEW_WCC_REDUCTIONS.md` | reviewed, with repairs listed in the review |
| The local part of weak censorship follows from one quantitative instability with a sign. | `feedback/LOCAL_DENSITY.md`, same review | reviewed, with repairs |
| "Null infinity is lost only through a visible singularity" is false for general matter satisfying the dominant energy condition; weighted strip theorem in outline. | `feedback/S1_SCRI.md` | written |
| Strong censorship (continuous metric, L² connection) follows from a density statement on tidal integrals; weak form; backward construction; table of model boundaries. | `feedback/SCC_DENSITY.md`, `feedback/SCC_WEAKFORM.md`, `feedback/SCC_BACKWARD.md` | written; the key proposition is from the repository cited in Section 4 and was checked here |
| Critical-norm energy estimate: exact boundary term at first order; resonant second-order coefficient is a Poisson kernel; second-order operator bound; structure of the third order; an exact Raychaudhuri identity for the frequency shift. | `feedback/LOG_ENERGY.md`, `feedback/SECOND_ORDER.md`, `feedback/THIRD_ORDER.md` | written |
| A vacuum vertex with regular interior and shear-free past cone is a regular point; Kasner (−1/3, 2/3, 2/3) shows that interior rigidity is false. | `feedback/VACUUM_VERTEX.md` | written |
| Loss of regularity at the Cauchy horizon of a vertex from decaying perturbations (no growing mode needed), linear, C² formulation only. | `feedback/MECHANISMS.md`, `feedback/HORIZON_LOSS.md` | written; conditional on a conormal estimate when the homothety drifts |

Both reductions end at the same open case: a smooth naked singularity with a vertex (a first singular point with a
regular past light cone, visible from infinity). The independent run reached equivalent reductions
(`astra/REPORT_8.md`, `astra/REPORT_9.md`), and so did the repository cited in Section 4.

## 3. Statements that were tested and refuted

Recorded because they are natural and were believed for some time here.

- Monotonicity of the positivity margins in the cone label (`feedback/MONOTONE.md`).
- Log-convexity of the amplitude function, and the positive-measure representation at interior labels, in dimension 4 (`feedback/LOGCONVEX.md`).
- "Positive blueshift implies a growing interior perturbation" (`feedback/GROWTH_A.md`, `feedback/GROWTH_B.md`).
- Transfer of the 2+1-dimensional C^k argument to 3+1 dimensions (`feedback/TRANSFER_2P1.md`).
- "Naked implies unstable" as a principle independent of the matter model: the Einstein–SU(2) sigma model has stable smooth naked self-similar solutions (`feedback/PARITY.md`).
- "One trapped surface implies complete null infinity" without symmetry (`feedback/TRAPPED_TO_SCRI.md`).
- Small normalized energy at one time implies regularity at smaller scales (`feedback/CRITICAL_REG.md`).
- A critical-norm energy estimate on backgrounds that are not vacuum solutions (`feedback/LOG_ENERGY.md`).
- Twist growth driven by the shear of the past cone (`feedback/TWIST.md`).
- Ten further candidate mechanisms for the instability of a naked vertex (`feedback/MECHANISMS.md`).

## 4. Related concurrent work

The reduction in `feedback/FULL_SCC_REDUCTION.md` overlaps with the public repository
`github.com/SRestia/strong-cosmic-censorship` (30 December 2026), found after our reduction was written.
The spherical threshold-to-collapse step is claimed in Physics Commons submission 8444. No priority is claimed
for the overlapping parts. Prior-work searches are recorded in `PRIOR_WORK*.md` and `feedback/PRIOR_WORK_*.md`;
they are incomplete.

## 5. Layout

| path | content |
|---|---|
| `LIT.md`, `ROUTES.md`, `PRIOR_WORK*.md` | literature pass and route notes |
| `feedback/` | reports (`*.md`), reviews (`REVIEW_*.md`), and one script folder per report |
| `feedback/rigor/`, `feedback/modes/` | verified computations |
| `lean/` | Lean 4 project; `lean/Censorship/Index.lean` imports every finished library; `lean/INDEX.md` lists the theorems and the hypotheses that Lean does not prove |
| `astra/` | snapshot of the independent run (reports `REPORT*.md`, proofs `ROUND*_*.md`) |
| `papers/` | notes on sources; PDFs are not in the repository |

Build of the Lean libraries: `cd lean && lake exe cache get && lake build Censorship`.
Python scripts use a `uv` environment per folder; environments are not in the repository.

## 6. Notes on this public version

1. Absolute paths of the working machine are replaced by the placeholders `<repo>`, `<astra>`, `<astra_b>`, `<tmp>`, `<python>`, and `<path>`. A script that contains `<repo>` runs after you replace it by the path of your checkout.
2. Copies of third-party papers and data are not included. The reports cite each source by identifier. These folders and files are removed:
   - `feedback/liliu_higher/lit/`, `feedback/liliu_higher/src/`, `feedback/shape/lit/`, `feedback/nosym/src/`, `feedback/join/refs/`, `feedback/higher_dim/lit/`, `feedback/neck/lit/`, `feedback/neck2/lit/`
   - `papers/gemini/`, `papers/*.pdf`
   - `feedback/rigor/ref/RefA.dat`: the Reiterer-Trubowitz data file. It is the ancillary file of arXiv:1203.3766; fetch it from there.
   - `feedback/modes/refAB.pkl`: regenerate it with `feedback/modes/pack.py`.
   - `lean/Nontrap/Data.lean`: integer coefficients derived from that data file. Generate it with `lean/Nontrap/gen/gen.py` after fetching the data file. Until then the libraries `Nontrap` and `Censorship` do not build; every other library builds without it (for example `lake build Flrw`).
3. Transcripts of tool sessions and compiled binaries are not included. The sources and build commands are in the corresponding folders.
4. The repository is released under the MIT license (file `LICENSE`). Statements quoted from other authors remain theirs.

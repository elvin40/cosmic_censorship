# Public Lean 4 code reusable for PDE analysis and general relativity

Survey date: 2026-12-30. 34 web searches, 21 page summaries, plus direct reads of READMEs, file trees, and module docstrings.

## How much was checked
- Nothing was downloaded as a repository, built, or axiom-audited. "Present" means a file or README says so.
- "Docstring read" means I read the module header. I counted no `sorry` in 19 TauCeti files that I read. That is not a whole-library check.
- Last commit dates come from the GitHub commit feed. Toolchains come from `lean-toolchain`.
- Current Mathlib master is Lean v4.38.0-rc2. A repository on an older toolchain needs a port. Only TauCeti tracks master (stated in its README).
- "Not found" means not found by web search, or in the TauCeti `Analysis`, `Geometry`, and `AlgebraicTopology` file trees. No GitHub code search was done.
- All repositories below except Mathlib are recent, mostly AI-written, and unrefereed unless noted.

## Main finding
[TauCeti](https://github.com/TauCetiProject/TauCeti) covers parts of almost every component. It is an AI-written library downstream of Mathlib, incubated by the Lean FRO and the Mathlib Initiative. License Apache-2.0. Toolchain v4.38.0-rc2, last commit 2026-12-30. Size: `Analysis/` 238 MB, `Geometry/` 208 MB of source. Review is by AI against human-written rubrics. Plans are in [TauCetiRoadmap](https://github.com/TauCetiProject/TauCetiRoadmap). A roadmap entry is a plan, not a proof.

Paths below that start with `TC:` are relative to `TauCeti/` in that repository.

## 1. Lorentzian geometry and Einstein equations

| Source | What exists | Completeness and limits | Lean, license, last commit, size |
|---|---|---|---|
| [Mathlib](https://github.com/leanprover-community/mathlib4) | Riemannian metrics; [Levi-Civita connection](https://github.com/leanprover-community/mathlib4/pull/36845) (merged 2026-08) | Positive-definite only. No Lorentzian, Ricci-flat, or causal theory found | master, Apache-2.0 |
| TC: `Geometry/Manifold/Lorentzian/` (46 files, 0.6 MB); `.../CovariantDerivative/LeviCivita/Nondegenerate/`; `.../Curvature/` | Lorentzian metrics, time orientation, I+/J+, null hypersurfaces, null second fundamental form, optical functions, model spacetimes incl. Schwarzschild; Levi-Civita for any nondegenerate metric, contracted Bianchi, Einstein tensor, Riemann, Ricci, Weyl | Docstrings read for metrics, causality, null hypersurfaces. No Einstein-scalar, no constraint equations, no harmonic gauge found. I did not check whether the Weyl files allow indefinite signature. Roadmaps: [Lorentzian](https://github.com/TauCetiProject/TauCetiRoadmap/tree/main/TauCetiRoadmap/LorentzianGeometry), [constraints](https://github.com/TauCetiProject/TauCetiRoadmap/tree/main/TauCetiRoadmap/EinsteinConstraintEquations) (planned) | see above |
| [or4nge19/pseudo-riemannian](https://github.com/or4nge19/pseudo-riemannian) | Any signature: Levi-Civita, geodesics, exponential map, Gauss-Codazzi, causality and Cauchy hypersurfaces, Einstein-Hilbert variation, Einstein-scalar system, energy conditions, Penrose singularity theorem, scalar wave current | README detailed. "Owed": Jacobi fields, conjugate points, a non-constant Einstein-scalar solution in dim >= 2 | v4.36.0, Apache-2.0, 2026-12-28, 846 files / 13.5 MB |
| [drdedge/pseudo-riemannian-lean](https://github.com/drdedge/pseudo-riemannian-lean) | Chart-level: Riemann, Ricci, Weyl, Bianchi, null Raychaudhuri, ADM with Hamiltonian and momentum constraints, scalar stress, exact solutions | Claims no `sorry`. Coordinate chart only. No harmonic gauge mentioned | v4.36.0, Apache-2.0, 2026-12-22, 56k lines (at v0.5.0) |
| [iphysresearch/singularity-theorems-formalization](https://github.com/iphysresearch/singularity-theorems-formalization) | Smooth focusing; C² Hawking-Penrose causal geometry | README claims 15 main theorems, hypotheses in the types. No initial data, MGHD, or censorship claims | v4.33.1, Apache-2.0, 2026-12-12, 820 modules |
| [PhysLib](https://github.com/leanprover-community/physlib) `PhyslibAlpha/Relativity/General/` | Coordinate Christoffel/Riemann/Ricci, field equations, vacuum, Schwarzschild, Reissner-Nordström, linearized gravity with Lorenz gauge | Alpha tier: light review, no maintenance promise. Coordinate level. Special relativity and tensors in `Physlib/Relativity/` | v4.37.1, Apache-2.0, 2026-12-29, 112 GR files |
| [richardsondx/lean-geometry-pde](https://github.com/richardsondx/lean-geometry-pde) | Pseudo-Riemannian curvature, Ric=0 for Kerr on a chart, some Sobolev | Early; README status is internally inconsistent | v4.36.0, MIT, 2026-12-04, 39 files / 0.9 MB |
| [BrandonMYates/grlab](https://github.com/BrandonMYates/grlab) | Coordinate curvature, exact solutions | Proof of concept; no Bianchi identities | v4.32.0, Apache-2.0, 2026-08-27, 4.4k lines |

## 2. Sobolev spaces

| Source | What exists | Completeness and limits | Lean, license, last commit, size |
|---|---|---|---|
| Mathlib | Bessel-potential `H^{s,p}` on tempered distributions ([docs](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/Distribution/Sobolev.html)): monotonicity, derivatives at p=2, `s>d/2` gives Fourier transform in L¹; Gagliardo-Nirenberg-Sobolev for C¹ compact support | No weak-derivative spaces on domains, no traces, no extension, no Rellich | master, Apache-2.0 |
| TC: `Analysis/Sobolev/` (16 MB) | `W^{k,p}` on domains; `H^s(ℝⁿ)` algebra for `s>n/2`; tame product estimate for `s>0`; embeddings, Morrey, Gagliardo-Nirenberg; Rellich-Kondrachov; extension (including Seeley reflection); traces on half-space and Lipschitz domains | Docstrings read for algebra and tame product. Algebra estimate is on ℝⁿ | TauCeti |
| [alejandro-soto-franco/EllipticPDE](https://github.com/alejandro-soto-franco/EllipticPDE) ([paper](https://arxiv.org/abs/2609.32561)) | `H^k`, `W^{k,p}`, extension from bounded C¹ domains, Morrey, GNS, Rellich-Kondrachov | No trace operator. Claims no `sorry`, standard axioms | v4.35.0, Apache-2.0, 2026-12-21, 321 files / 3.8 MB |
| [scottnarmstrong/DeGiorgi](https://github.com/scottnarmstrong/DeGiorgi) ([paper](https://arxiv.org/abs/2604.05984)) | `W^{1,p}` on balls, extension, Poincaré | Balls only | v4.29.0-rc6, Apache-2.0, 2026-04-08, Sobolev part ~20k lines |
| [mario-ullrich/Lean-FunctionSpaces](https://github.com/mario-ullrich/Lean-FunctionSpaces) | Besov, Triebel-Lizorkin, Sobolev, Bessel; Lipschitz domains; traces; manifolds | Claims no `sorry`. Characterization-oriented | v4.36.0, Apache-2.0, 2026-12-09, 136k lines |
| [gmt-foundations](https://github.com/willmfeldman/gmt-foundations) | Rellich with trace on the unit ball, BV, perimeter | Claims no `sorry` | v4.36.0, Apache-2.0, 2026-12-09, ~60k lines |
| [abenenson/rellich-kondrachov](https://github.com/abenenson/rellich-kondrachov) | H¹ to L² compactness on compact Riemannian manifolds | Single result | v4.29.1 (partial 4.34.1 branch), Apache-2.0, 2026-11-30 |
| [Carleson project](https://github.com/fpvandoorn/carleson) | Interpolation, maximal functions | Not Sobolev; much is upstreamed to Mathlib ([paper](https://arxiv.org/abs/2609.31334)) | v4.37.0-rc2, Apache-2.0, 2026-12-27, ~35.6k lines |
| [sphere-eversion](https://github.com/leanprover-community/sphere-eversion) | h-principle; no Sobolev content expected (files not inspected) | Not relevant | v4.35.0, Apache-2.0, 2026-10-17 |

## 3. Hyperbolic PDE

| Source | What exists | Completeness and limits | Lean, license, last commit, size |
|---|---|---|---|
| TC: `Analysis/PDE/SymmetricHyperbolic/` (39 files, 0.57 MB) | Linear local energy inequality, finite speed of propagation, domain of dependence (docstring read); quasilinear definitions and local uniqueness on lenses (read); Friedrichs difference scheme with uniform higher-order bounds and Arzelà-Ascoli compactness (read) | No existence theorem found: the Friedrichs chain stops at a convergent subsequence. No quasilinear local well-posedness. [Kato-theorem roadmap](https://github.com/TauCetiProject/TauCetiRoadmap/tree/main/TauCetiRoadmap/QuasilinearHyperbolicSystems) is a plan | TauCeti. `PDE/Kato/` is the Kato inequality, not Kato's theorem |
| TC: `Analysis/PDE/Wave/` (57 files, 1.4 MB) | d'Alembert, Duhamel, energy, Cauchy problem with `\dot H^γ` data, Strichartz, null forms, Riesz distributions, semilinear energy | Flat space, constant coefficients | TauCeti |
| [truth-mines](https://github.com/tomato414941/truth-mines/pull/1097) PRs | Finite-energy well-posedness for some linear wave equations | Unmerged PRs; author's own caveats; license and toolchain not checked | not checked |
| [OpenAI NavierStokesAndEuler](https://github.com/openai/NavierStokesAndEuler) | Blowup certificates with problem-specific Sobolev/commutator lemmas | Not a general library. A third party reports statement mismatches (not checked) | v4.34.0-rc2, Apache-2.0, 2026-09-10, 2659 files |

## 4. Elliptic theory

| Source | What exists | Completeness and limits | Lean, license, last commit |
|---|---|---|---|
| TC: `Analysis/PDE/` (39 MB) | Dirichlet, Neumann, Robin, Fredholm alternative, regularity, Schauder, Gårding, Harnack, maximum principles; Cauchy-Riemann unique continuation | Unique continuation found only for Cauchy-Riemann operators. `Inequalities/Carleman` is the sequence inequality, not a Carleman estimate | TauCeti |
| EllipticPDE (row above) | Existence, uniqueness, Fredholm alternative, interior H² and Hölder regularity | No boundary H² claim, no unique continuation | v4.35.0, Apache-2.0, 2026-12-21 |
| [EscauriazaSereginSverak](https://github.com/scottnarmstrong/EscauriazaSereginSverak) | Carleman inequalities, unique continuation, backward uniqueness for the heat operator | Parabolic, dimension 3. Claims no `sorry`, standard axioms, CI badge | v4.35.0-rc2, Apache-2.0, 2026-10-03 |
| DeGiorgi (row above) | De Giorgi-Nash-Moser interior regularity | Divergence form, interior | v4.29.0-rc6 |

## 5. Microlocal analysis

| Source | What exists | Completeness and limits |
|---|---|---|
| TC: `Analysis/Pseudodifferential/` (18 MB) | Symbols, composition, adjoints, parametrices, Sobolev mapping, Calderón-Vaillancourt (docstring read, 880 lines), elliptic regularity, manifolds and bundles, Gårding for elliptic operators | No sharp Gårding, no Egorov found |
| TC: `Distribution/WaveFrontSet`, `Fourier/LittlewoodPaley`, `BesovSpace/Paraproduct`, `TemperedDistribution/BesselCommutator` | Wave front sets (also Sobolev), Littlewood-Paley, paraproduct estimates and commutators, one piece of Kato-Ponce (docstring read) | No general Coifman-Meyer multiplier theorem and no propagation of singularities found |
| [Semiclassical roadmap](https://github.com/TauCetiProject/TauCetiRoadmap/tree/main/TauCetiRoadmap/SemiclassicalAnalysis) | Layer 5: semiclassical defect measures | Plan only. No defect measure or H-measure file found |

Mathlib and other projects: nothing found.

## 6. Spectral theory

| Source | What exists | Completeness and limits | Lean, license, last commit |
|---|---|---|---|
| Mathlib | Compact operators; Fredholm definition, composition, open set, locally constant index (merged 2026-07/08) | [Compact-perturbation PR](https://github.com/leanprover-community/mathlib4/pull/43906) closed, apparently not merged | master |
| TC: `Analysis/Fredholm/` (130 files, 2 MB) | Atkinson/Calkin, semi-Fredholm, compact and small perturbation, analytic Fredholm, essential norm (read) | - | TauCeti |
| TC: `Normed/Algebra/HolomorphicFunctionalCalculus/Riesz/`, `Normed/Operator/Compact/SpectralProjection` | Riesz idempotents, multiplicity conservation under perturbation (read) | - | TauCeti |
| TC: `Normed/Operator/MeasureNoncompactness`, `LinearPMap/EssentialSpectrum` | Ball measure of noncompactness χ, `r_χ = lim χ(T^n)^{1/n}`, `r_χ <= spectral radius`; discrete/essential spectrum (read) | Nussbaum formula (`r_ess = r_χ`) not found | TauCeti |
| [BerMoha/SpectralTheory-Lean](https://github.com/BerMoha/SpectralTheory-Lean) | Drazin inverses | Fredholm spectra are scope only | v4.35.0, Apache-2.0, 2026-12-29 |

## 7. Topology

| Source | What exists | Completeness and limits | Lean, license, last commit |
|---|---|---|---|
| TC: `AlgebraicTopology/Singular/` | No-retraction, Brouwer on compact convex sets, invariance of domain for manifolds, Jordan-Brouwer, local degree, fixed-point index (docstrings read for the first three) | Analytic Brouwer/Leray-Schauder degree API not checked. `Geometry/Manifold/Degree/` also exists | TauCeti |
| Mathlib | [Invariance of domain via Brouwer PR](https://github.com/leanprover-community/mathlib4/pull/36770) | Open, not merged | - |
| [harfe/fixed-point-theorems-lean4](https://github.com/harfe/fixed-point-theorems-lean4) | Brouwer, Kakutani | Small, self-contained; vendored by EllipticPDE | v4.35.0, permissive (MIT per EllipticPDE), 2026-10-26 |
| [vltanh/lean4-fixed-point](https://github.com/vltanh/lean4-fixed-point) | Brouwer via Sperner/KKM | - | v4.36.0-rc2, Apache-2.0, 2026-11-08 |
| [math-xmum/Brouwer](https://github.com/math-xmum/Brouwer) ([paper](https://arxiv.org/abs/2607.05987)) | Scarf to Brouwer, Nash | - | v4.35.0, MIT, 2026-12-08 |

## 8. Verified numerics and certificates

| Source | What exists | Completeness and limits | Lean, license, last commit |
|---|---|---|---|
| [realfp](https://github.com/schlafly1/realfp) ([ODE docs](https://github.com/schlafly1/realfp/blob/main/docs/ODE.md)) | Interval arithmetic; verified ODE enclosures (Lohner, Taylor models) with `ode_sound` over `HasDerivAt`; GPU checkers | Some tactics need `native_decide`. README warns against v4.38.0-rc2 | v4.37.1, Apache-2.0, 2026-12-27 |
| [LeanCert](https://github.com/alerad/leancert) | Interval bounds for elementary functions and erf, root finding, integrals | Default mode uses `native_decide`; kernel mode exists. No ODE | v4.37.1, Apache-2.0, 2026-12-25 |
| [RadiiPolynomial](https://github.com/IlPreteRosso/RadiiPolynomial) ([paper](https://arxiv.org/abs/2610.02335)) | Radii-polynomial method, Taylor and Chebyshev series, ODE initial-value problems; uses LeanCert | No PDE | v4.37.1, no LICENSE file found, 2026-12-27 |
| [girving/interval](https://github.com/girving/interval) | Software floating-point intervals, complex boxes, exp/log/pow | No integration or ODE | v4.35.0, Apache-2.0, 2026-11-29 |
| [leanprover/sos](https://github.com/leanprover/sos) | `by sos`, rational certificates, LDLᵀ, replayable witnesses | Pure Lean search; rational witnesses only | v4.37.1, Apache-2.0, 2026-12-24 |
| Mathlib | `positivity`, `polyrith`/`linear_combination`, `Matrix.PosSemidef`, LDL | No interval tactic for reals. [SOS tactic PR](https://github.com/leanprover-community/mathlib4/pull/42336) closed, apparently not merged | master |
| [Intval2Lean](https://github.com/ryendo/Intval2Lean) | Certificates from INTLAB, kv, IntervalArithmetic.jl | External proof generator | v4.33.1, Apache-2.0, 2026-12-26 |

## 9. Large AI-written repositories and related records

| Source | General analysis content | Lean, license, last commit, size |
|---|---|---|
| [Riemann hypothesis, community rewrite](https://github.com/leanprover-community/riemann-hypothesis) | `src/Lib/General/Analysis/` has Fourier transforms, Gaussian integrals, holomorphic integrals, "PackingAndSobolev"; also measure and integral-operator files. Small, shaped for number theory | v4.38.0-rc2, Apache-2.0, 2026-12-21, ~306k lines of code |
| [constantterm/gln](https://github.com/constantterm/gln) | No analysis library visible in top-level layout; no Sobolev/Fredholm/PDE paths in the (truncated) tree | v4.34.1, Apache-2.0, 2026-12-29, ~18M lines (press figure) |
| [openai/math](https://github.com/openai/math) `lean/` | Per-problem code (`OAI/Analysis/...`: operator algebras, Fourier wave packets, Coulomb, etc.). Nothing that looks like a general Sobolev or PDE library. Penrose item is [partial and conditional](https://thsis.org/ledger/openai-math-260) | v4.34.1, Apache-2.0, 2026-12-27 |
| [Lean Pool](https://github.com/LeanPool/lean-pool) | Archive of 672 projects (~56M lines). Not searched project by project | v4.36.0, Apache-2.0 |
| [cosmosgeek0/Penrose](https://github.com/cosmosgeek0/Penrose) | "Proof candidate"; README says the formal argument requires additional geometric and analytic data | v4.34.1, no license found, 2026-12-15 |
| Penrose records on Zenodo ([example](https://zenodo.org/records/24945423)) | Small problem-specific files | not checked |
| Critical collapse | A [5D Choptuik computer-assisted proof](https://zenodo.org/records/25582424) (interval code, no Lean found). No Lean formalization found | - |
| [Physics Commons](https://github.com/OpenRSI-Foundation/physics-commons) | Problem list with per-problem checkers, some Lean. No "AI-checked" label seen in the README | CC BY 4.0 / Apache-2.0 |

## What could be reused today, ranked by usefulness

1. **TauCeti**: Sobolev (algebra, tame, Rellich, trace, extension), pseudodifferential calculus, Fredholm and Riesz projections, symmetric-hyperbolic energy and finite speed, wave theory, Lorentzian causality and null geometry, Brouwer and invariance of domain. Same toolchain as current Mathlib.
2. **Mathlib**: base layer (Bessel Sobolev, GNS, compact and Fredholm operators, Riemannian Levi-Civita).
3. **or4nge19/pseudo-riemannian**: the closest to an Einstein-scalar setup (field equations, Gauss-Codazzi, causality, Penrose theorem). Needs a port from v4.36 (effort unknown). It overlaps TauCeti Lorentzian code, so choose one set of metric definitions first.
4. **realfp, LeanCert, RadiiPolynomial**: rigorous ODE and interval certificates. Decide early whether `native_decide` trust is acceptable.
5. **leanprover/sos**: polynomial inequalities with rational certificates.
6. **EllipticPDE, DeGiorgi**: compact, documented elliptic alternatives to TauCeti.
7. **EscauriazaSereginSverak**: the only substantial Carleman-estimate code found (parabolic).
8. **drdedge, PhysLib Alpha**: explicit coordinate and ADM computations as cross-checks.
9. **Lean-FunctionSpaces**: Besov and fractional-order characterizations.

First check before adopting any item: build it, run `#print axioms` on the theorems used, and read their statements.

## What is missing entirely (not found)

- Local existence for quasilinear symmetric hyperbolic or wave systems (Kato, Hughes-Kato-Marsden), continuation criteria, and data-to-solution continuity. Only plans and a Friedrichs compactness step.
- Einstein equations as a PDE problem: harmonic/wave gauge reduction, propagation of constraints, local well-posedness, MGHD. Constraint solving is a roadmap.
- Microlocal defect measures, H-measures, propagation of singularities.
- General Coifman-Meyer theorem.
- Nussbaum's formula for the essential spectral radius.
- Unique continuation for general second-order elliptic or wave operators (Aronszajn, Tataru, Carleman for waves).
- Verified PDE-level computer-assisted proofs (Chebyshev/Fourier discretizations of PDE operators with rigorous tail bounds).
- Critical collapse, self-similar Einstein-scalar solutions, and censorship statements.

# Extendible developments on closed 3-manifolds: what is open, what is excluded (2027-01-01)

**Link to WCC/SCC:** the campaign treats strong cosmic censorship (SCC) for generic smooth vacuum data on a closed Cauchy surface as the remaining open case. A stable Cauchy horizon in that setting refutes it. Weak censorship (WCC) is not touched here.

**Result: closes the closed-universe case, with a negative answer, conditional on the accepted external result.** The same external release already contains the closed case. Paper V, Theorem "Collapse on closed Cauchy surfaces" (label `thm:closed-data`), states: on **every** closed connected 3-manifold and for **every** Λ, an open set of vacuum data has developments that extend as vacuum solutions through a regular Cauchy horizon. The extension has any prescribed finite regularity. A formal Lean statement exists (`multipleVacuumSingularities`). The search for an *independent* mechanism does not close: I found none for Λ = 0 at the level of C² or locally square-integrable connection. Compact Cauchy horizons of smooth extensions are excluded as a stable mechanism (nowhere dense).

**Implication:** if the campaign accepts the external result, it must also accept that generic SCC on closed 3-manifolds is false for continuous, Lipschitz, C², and C^k extensions, each finite k, in topologies of high finite order. No further effort on a proof of the unrestricted statement is justified. The remaining targets are restricted statements (Section 6).

**Verdict: bad** for the goal "prove SCC for generic vacuum data on closed manifolds". **Good** for the compact-horizon theorem, which survives all examples. **Neutral** for the conditional theorems of the campaign.

One author (AI), one session, no second reader. Marks: **[PROVED]** = argument written here. **[CITED]** = source opened, number given. **[PROJECT]** = result of this repository, not re-proved. **[INFERENCE]** = my reasoning, not a proof. **[NOT OPENED]** = I did not see the source.
[I], [III], [IV], [V] = papers of family 390 in `openai/math`, commit a2bbc6fd79. Line numbers refer to `build/main.tex`.

---

## 0. Summary

| no. | statement | level |
|---|---|---|
| 0.1 | The closed case is stated, proved on paper, and formalized in the external release. Earlier files of this repository describe only the ℝ³ case | [CITED]; proof on paper read (Section 1.2), inputs not verified |
| 0.2 | One failure of SCC that is open in the data **on a ball** refutes SCC on every closed 3-manifold that carries one such datum | [PROVED], Proposition 1 |
| 0.3 | Smooth vacuum data on closed Σ with a compact Cauchy horizon in a smooth Ricci-flat extension are nowhere dense | [PROJECT] DEGENERATE Corollary 6, with cited theorems |
| 0.4 | The external horizon is not compact and not compactly generated. Its generators are past incomplete, and those of a compact future horizon are past complete | [PROVED] from quoted rates, Proposition 2 |
| 0.5 | Stability of a horizon at order j requires (frequency growth rate)·(j − ½) < (decay rate). The external horizon satisfies this at the needed orders. Kerr with Λ = 0 and the flat compact model do not for j ≥ 1 | formula [CITED] for the external horizon; comparison [PROVED] for model functions |
| 0.6 | A collapsing tip with a stable horizon at order j requires ν̄₊ < κ₋ (Section 4.3) | [PROVED] as algebra from two quoted formulas |
| 0.7 | For Λ > 0, near Schwarzschild–de Sitter, the C⁰ formulation is expected to fail by a second mechanism | conditional; Section 5 |

---

## 1. The closed case in the external release

### 1.1 The statement

[CITED: V, lines 428–446] Let Σ be a closed connected smooth 3-manifold and Λ ∈ ℝ. Fix J large and finitely many open intervals of exponents. Then:
- there is a nonempty relatively open set of H^J × H^{J−1} constraint data for Ric = Λg on Σ, and smooth data are dense in it;
- each development has n causally unrelated collapse regions with unbounded curvature;
- in each region an open set of observers crosses "a regular Cauchy horizon";
- there is a continuum of distinguishable level-J vacuum extensions with the same Λ.

"Level J" means spacetime H^J locally, with charts in H^{J+1}. The formal statement requires a C⁴⁰ metric in addition. Smooth data have smooth developments. The extension across the horizon has the finite regularity only. [V] says this itself: "We do not deduce a smooth passage by taking J → ∞" (lines 418–419).

**Lean.** [CITED: `lean/ComparatorChallenges/MultipleVacuumSingularities.lean`, lines 1165–1176, read with its definitions]
- The theorem quantifies over every closed connected 3-manifold, every Λ, and every n > 0. It has no analytic hypothesis.
- `Basin` contains openness in the full constraint set, nonemptiness, and density of smooth data.
- `Continuation.Good` requires a connected, strongly causal spacetime that solves Ric = Λg, contains the development as a proper open subset, and has a future Cauchy horizon equal to the boundary of the development. The horizon is a null C² hypersurface.
- The reference file ends with `sorry` by design. The proof module `VacuumCollapse/StableAttractors/MultipleVacuumSingularities.lean` derives it from `theorems_A_B_C`. I read its last 60 lines. I built nothing.
- The third-party kernel check reported in CHECK_OPENAI_LEAN.md covers only `cosmicCensorship`. **So no kernel check of the closed case is known to us.**
- Text scan of the proof module and all its project imports (4,650 files, 69 MB, comments removed): no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, or `extern`. Two files contain `unsafe`, both in tactic code: an attribute registration (`Price/Lex.lean`) and the generation of a certificate that the kernel then checks (`Global/Q/DN/PolyProof.lean`). Outside the project only Lean, Std, and Mathlib are imported. A text scan does not replace a kernel run.

### 1.2 The argument on paper

I read [V], Section "Several collapse regions on a closed Cauchy surface" (lines 4302–4750), in full. The steps:
1. *Background.* Every closed Σ has smooth vacuum data with Λ = 0 and no Killing initial data: h with scalar curvature −6 and no conformal Killing field, and k = h.
2. *Gluing.* The background is enlarged by a factor B. Asymptotically flat data, close to the self-similar model on a unit ball D_a, replace a ball of radius √B. The constraint error tends to 0. The linearized operator is inverted uniformly by three limits: the insertion, the closed background, and the flat punctured space.
3. *Collapse is local.* The attraction theorem ([V] Theorem `thm:local`) has hypotheses only on the data on the ball.
4. *Λ.* The effective constant at scale e^{−τ} is e^{−2τ}Λ, so it tends to 0 at the tip. Any Λ is reached by a change of units.
5. *The horizon patch is not in the development.* Curvature peaks lie in the past of each point of the patch. A compact causal diamond would contain them.

I found no gap in steps 1, 2, and 5. Step 2 is a standard gluing argument: no Killing data on either piece, separated supports, and removable punctures. Step 3 is the unverified part (S1 and S2 of CHECK_OPENAI_COLLAPSE.md).

### 1.3 Why the surface does not matter

> **Proposition 1 [PROVED].** *Let D be a closed 3-ball, J large, and 𝒰 a set of vacuum data on D, relatively open in H^J × H^{J−1}(D). Assume for each d ∈ 𝒰:*
> - *(a) a globally hyperbolic vacuum development R of the interior of D, which embeds in the maximal development of every datum on a larger surface that restricts to d;*
> - *(b) a C^k vacuum spacetime R′ ⊃ R, k ≥ 2, with a nonempty relatively open patch P ⊂ ∂R ∩ R′, such that R is locally a past set at P;*
> - *(c) for each p ∈ P a sequence y_n ∈ R with |Riem|² unbounded along it, such that for each n and each sequence x_m → p in R, y_n ∈ J⁻(x_m) for all large m, and y_1 ≤ y_n for all n.*
>
> *Let Σ be a 3-manifold and ι: D → Σ an embedding. Then the data on Σ with ι\*d ∈ 𝒰 form an open set, and each of them has a maximal globally hyperbolic development M with a proper C^k vacuum extension.*

*Proof.* Restriction to D is continuous, so the set is open. By (a) R embeds in M. This is the usual localization of uniqueness to domains of dependence; [V] uses Theorem 8.3 of paper II for it. Let p ∈ P and suppose that x_m → p in R′ has a limit z ∈ M. J⁻(z) is closed in M and contains all y_n. So y_n ∈ J⁺(y_1) ∩ J⁻(z), a compact set. This contradicts (c). So no point of P has a partner in M from which it cannot be separated. Take a small neighborhood O of a point of P with O ∩ ∂R ⊂ P and O ∩ R connected. The union of M and O along O ∩ R is then Hausdorff. It is a proper C^k vacuum extension of M. ∎

- [V], Theorem `thm:local` and lines 4700–4750, supply (a), (b), and (c). The gluing of 1.2 supplies one datum on each closed Σ.
- **Consequence.** The closed case and the asymptotically flat case of SCC have the same local obstruction. "Σ is closed" gives no protection.
- *Smooth extensions.* The launch condition of [I] is also a condition on a disk: every smooth launch in an H^j × H^{j−1} ball on the disk has the evolution ([I], `Va3.2`, lines 17118–17128, and the lemma on vacuum data inside the launch ball, line 19505). [I] Theorem A (3) gives a smooth extension across the horizon without one generator. With Proposition 1 and the gluing of 1.2 this gives an open set on each closed Σ with **C^∞** vacuum extensions. **[INFERENCE]** I did not check that the gluing keeps the high-order launch ball of [I]. This is the subject of the other run.

---

## 2. Compact Cauchy horizons

### 2.1 Known examples in vacuum, Λ = 0

| example | horizon | size of the family | extendible | source |
|---|---|---|---|---|
| Misner × T², flat Kasner (1,0,0) | compact, closed generators | finite-dimensional | smooth | [CITED] Petersen 1903.09135, Example 1.6, for the 2D factor |
| Taub–NUT on S³ | compact, two (both are smooth) | finite-dimensional | smooth, not unique | quoted in the papers below |
| generalized Taub–NUT (Moncrief) | compact, closed generators | infinite-dimensional, analytic, one Killing field in general | analytic | [CITED] abstract and Section on conclusions of Moncrief–Isenberg 1807.10141. The 1984 paper: [NOT OPENED] |
| smooth Gowdy-symmetric generalized Taub–NUT on S³ | compact, past horizon at t = 0 | two free functions S\*\*, Q\* with S\*\*(0) = S\*\*(π) | smooth | [CITED] Beyer–Hennig 1106.2377, Theorem 3.1 |
| polarized T³ Gowdy with asymptotic velocity 1 on an interval | noncompact patch | infinite-dimensional, infinite codimension | smooth | [PROJECT] FLAT_KASNER Example 5 |
| polarized Gowdy on S³ | no compact horizon | – | the development is inextendible for an open dense set within the class | [PROJECT] GOWDY_TOPOLOGIES Theorem 1, quoting Chruściel–Isenberg–Moncrief |
| polarized Gowdy on S² × S¹, for example the quotient of the Schwarzschild interior | compact, at the end where all angles have a flat limit | exceptional within the class | smooth at that end | [PROJECT] GOWDY_TOPOLOGIES Section 8 |

None of these families is open in the space of all vacuum data. In the first five the reason is a Killing field or a symmetry assumption. For T³ Gowdy the extendible data are nowhere dense already inside the class (Ringström, quoted in FLAT_KASNER).

### 2.2 Rigidity theorems with their hypotheses

| theorem | hypotheses | conclusion |
|---|---|---|
| Minguzzi 1406.5919, Theorem 1 and abstract; Larsson 1406.6194, abstract; quoted as Theorem 1.3 of 1809.02580 [CITED] | null energy condition; Cauchy horizon H compact, or compactly generated (Minguzzi) | H is smooth and totally geodesic. Generators of a past horizon are future complete, and dually |
| Friedrich–Rácz–Wald gr-qc/9811021, Theorem 4.1 [CITED] | smooth electrovacuum spacetime of their class B (compact null hypersurface N with closed generators, as in Taub–NUT); generators past incomplete | Killing field on a **one-sided** neighborhood, normal to N |
| Moncrief–Isenberg 1807.10141, Theorem 1 [CITED] | real **analytic** vacuum; N compact; the non-ergodic case | each generator is complete in both directions, or each is incomplete in one direction. In the second case a Killing field exists. A second one exists if the generators do not all close |
| Bustamante–Reiris 2006.08934, Theorem 1 [CITED] | compact non-degenerate Cauchy horizon in a smooth time-orientable spacetime (the paper treats vacuum) | all future generators have finite affine length; the candidate field is smooth |
| Gurriaran–Minguzzi 2108.04056, Theorem 3, Corollary 2 [CITED] | dominant energy condition; one future incomplete generator | surface gravity can be normalized to a nonzero constant; all generators are future incomplete |
| Hounnonkpe–Minguzzi 2506.20004, Theorem 4, Corollary 2 [CITED] | null energy condition; compact horizon | a smooth tangent field with ∇_n n = κn, κ constant, also for κ = 0 |
| Petersen–Rácz 1809.02580, Theorem 1.2 [CITED] | smooth Ricci-flat M; Σ closed acausal; H compact; κ constant and nonzero | nontrivial Killing field on H ∪ D(Σ) |
| Petersen 1903.09135, Theorem 1.4 [CITED] | the same | Killing field on a neighborhood of H ∪ D(Σ), both sides |
| DEGENERATE Theorem B [PROJECT]; D'Ambrosio hexagon:2612.06009 | smooth Ricci-flat; compact component of H⁺(S) | every generator is future incomplete, so κ ≠ 0 |

### 2.3 Consequence for an open set

> **Theorem A [PROJECT: DEGENERATE Corollary 6 and astra/ROUND9_COMPACT 93; inputs compared above].** *Let Σ be a closed 3-manifold. Smooth vacuum data (Λ = 0) whose development has a smooth Ricci-flat extension with a nonempty compact future or past Cauchy horizon are nowhere dense in the smooth topology.*

The chain is: compact ⇒ smooth, totally geodesic (2.2, row 1) ⇒ κ constant (row 6) ⇒ κ ≠ 0 (last row) ⇒ Killing field on D(Σ) (row 7) ⇒ Killing initial data on a constant mean curvature slice ⇒ nowhere dense by Beig–Chruściel–Schoen gr-qc/0403042, Theorem 1.3. **So yes: a compactly generated smooth Cauchy horizon forces a Killing field and excludes openness.** The generators need not close, and no analyticity is needed.

*Compactly generated horizons* give nothing more, since under the null energy condition they are compact (Minguzzi).

### 2.4 The gaps

1. **Noncompact horizons.** Every theorem in 2.2 uses compactness: for completeness, for recurrence of the generators, or for the covering argument. None says anything about a noncompact horizon.
2. **Finite regularity.** Petersen–Rácz Theorem 1.2 is stated for smooth metrics. Their Theorem 1.1 gives only a finite-order Killing equation on H if Ric vanishes to finite order there. I know of no Killing field theorem for C^k or Lipschitz extensions with a compact horizon. **Open.** In the example that I checked there is no stable candidate at C²: see 4.2, last row.
3. **Λ ≠ 0.** The energy conditions for null vectors do not see Λ. Theorem 1.2 of Petersen–Rácz is stated for Ricci-flat metrics. DEGENERATE 1.3 quotes a compact degenerate horizon with Λ > 0. So Theorem A is stated only for Λ = 0.

---

## 3. Noncompact horizons: does rigidity apply to the external horizon?

**No.** The rigidity theorems do not apply, and two of their conclusions are false for it.

> **Proposition 2 [PROVED, from quoted rates].** *Let a future Cauchy horizon H# be the similarity horizon of a discretely self-similar tip, with physical metric e^{2t}G, G periodic, t → −∞ at the tip. Let ν̄ be the mean logarithmic growth rate in t of the spatial covector along a generator, measured in G. If ν̄ < 2, the generator has finite affine length toward the tip. So H# is not compact and not compactly generated.*

*Proof.* Let p be the conserved-flow covector, f = |p|_G ~ e^{ν̄t} up to e^{o(t)}. Raising the index with the physical metric gives dt/ds ~ e^{−2t} f. So ds ~ e^{(2−ν̄)t+o(t)} dt, which is integrable at −∞. A compactly generated future horizon has past complete generators (Minguzzi 1406.5919, Theorem 1, dual form). ∎

- For [V], ν̄ is between 0.001κ and 0.02κ with κ < 10^{−3} ([III], lines 16579–16581). For [I], ν̄ = 0 on all generators except one, where ν̄ = χ with 0 < χ < 2 − κ (lines 4547 and 899). So Proposition 2 applies. [I] uses the same exponent 2 − κ on the contracting side (line 4494).
- The horizon has no Killing field: [V] (lines 4409–4414) keeps four independent curvature invariants near the tip, and a Killing field would annihilate all four.
- **A noncompact Cauchy horizon in the development of a compact Σ is allowed.** The generators, followed to the past, leave every compact subset of the extension and end at the missing tip. The argument "H is a compact graph over Σ" (DEGENERATE Theorem B, part 2) starts from compactness of H and does not apply.

*Alternatives for a generator of a future Cauchy horizon, followed to the past* [INFERENCE]:

| behavior to the past | example | rigidity |
|---|---|---|
| stays in a compact set | Taub–NUT, Misner | Theorem A if the whole horizon is compactly generated. A noncompact horizon with one trapped generator: open (ESTABLISHED_2, 6.2) |
| leaves every compact set, infinite affine length | inner horizon of Kerr toward i⁺ | none; controlled by the blueshift (Section 4) |
| leaves every compact set, finite affine length | the external tip | none; allowed by the rate condition (Section 4) |

---

## 4. Why the blueshift does not remove the external horizon

### 4.1 The interior mechanism

[CITED: V, lines 560–900, 1150–1230] In the collapsing region the metric is e^{−2τ}G, τ → +∞.
- One null ray Γ stays near the past similarity horizon. Its rescaled frequency decreases like e^{−κ_*τ}.
- The physical frequency grows like e^{(1−κ_*)τ}. **This is a blueshift. It is present and strong.**
- At Sobolev order j the transport rate per unit τ is
 **1 + (j − ½)γ, with γ = −κ on the slowest ray** ([III], equation `eq:critical-rate`, line 1275). (4.1)
- So the rate is negative exactly for j > ½ + 1/κ. Smooth or high-order data decay toward the periodic solution. Rough data can grow.
- Smooth data cannot contain the needed incoming waves at all scales. So wave collisions in the solution produce them again in each period, and added collisions make the error in this process contract. This removes the finitely many remaining modes. I did not verify this part.

### 4.2 The horizon

On the expanding side the length scale is e^{t}. The rate of the physical polarizations at order j is
 **−1 + (j − ½)ν̄** ([I], lines 1050–1060; [III], lines 16586–16590). (4.2)
ν̄ is the mean frequency growth on a trapped ray in this region. The horizon is regular at order j if, in essence,

> **(j − ½) ν̄₊ < 1, ν̄₊ = sup over trapped rays at the horizon.** (4.3)

- [V]: ν̄₊ ≤ 0.02κ and j ≤ 2s, s = ½ + 1/κ. The rate is −1 + 0.02κ(2s − ½) = −0.96 + 0.01κ < −0.95 (line 27592; recomputed). So the horizon is stable at the data order J ≈ 1.25 s.
- [I]: for a C^∞ extension (4.3) must hold for all j. So ν̄ ≤ 0 is needed. One generator has ν̄ = χ > 0. [I] makes ν̄ = 0 at the other pole, so that all remaining generators come from there. The exceptional generator is left out. Smoothness on it is open in [I].
- (4.3) concerns the high-frequency part. Finitely many modes remain, and [V] removes them by added feedback beyond the horizon ("cap feedback"), which does not change the vacuum region.

**Comparison with a horizon at infinite time.** Model [PROVED]: let φ = e^{−αv}, V = −e^{−κ_−v}, so φ = |V|^{α/κ_−}. If α/κ_− is not an integer, φ has j transversal derivatives in L² near V = 0 exactly for

> **(j − ½) κ_− < α.** (4.4)

(∫|V|^{2(α/κ_−−j)}dV < ∞ iff α/κ_− − j > −½. For real j the Sobolev order is the same.) **(4.3) is (4.4) with decay rate α = 1 and κ_− replaced by ν̄₊.** For j = 1 it is the known condition α/κ_− > ½.

| horizon | α | growth rate | (4.3)/(4.4) for j = 1 | known result |
|---|---|---|---|---|
| Kerr, Λ = 0 | 0 (polynomial decay) | κ_− > 0 | false for every subextremal a | C⁰ extendible: Dafermos–Luk 1710.01722, Theorem 1 [CITED]. Lipschitz inextendible near i⁺ under a Price law: Gurriaran 2603.17911, abstract [CITED] |
| Reissner–Nordström, linear waves | 0 | κ_− > 0 | false | Luk–Oh 1501.04598: generically not in W^{1,2}_loc [CITED, abstract] |
| spherical charged scalar field | 0 | κ_− > 0 | false | Van de Moortel 2001.11156: C²-inextendible, under decay assumptions [CITED, abstract] |
| external tip, [V] | **1** | ≤ 0.02κ < 2·10^{−5} | **true**, up to j = 2s and more | stable, as claimed |
| external tip, [I] | 1 | 0 off one generator | true for all j | smooth, as claimed |
| flat Kasner × T², compact horizon | 0 | κ = ½ | **false** | φ = log\|t\| solves the wave equation, see (4.5) |

(4.5) [PROVED]: for g = 2dtdx − t dx² one has g^{tt} = t and det g = −1, so □φ = ∂_t(t ∂_tφ) for φ = φ(t), and φ = log|t| is a solution. Its derivative is not in L². So a homogeneous wave, which is not excluded by any decay, makes the horizon singular at order 1. This agrees with the nonlinear result 2.3.

**In words.** The instability in black holes comes from infinite time outside: a perturbation has only slow decay, and its frequency grows exponentially. At the external horizon the perturbation is carried to larger length scales. This gives decay e^{−t} for free. The frequency growth is much slower. In a physical frame the net factor is e^{−(1−ν̄)t}. For ν̄ < 1 an observer who crosses sees a **redshift** of the late signals in the frequency, not a blueshift. Sbierski's criterion for Lipschitz inextendibility is used in 2603.17911 (abstract). I did not open his papers.

### 4.3 Can a cosmological vacuum horizon satisfy it?

> **Proposition 3 [PROVED, algebra from (4.1) and (4.2)].** *Let κ₋ be the least frequency decay rate on trapped rays of the contracting side, and ν̄₊ the largest growth rate on trapped rays at the horizon. An order j exists at which both ray conditions hold if and only if ν̄₊ ≤ 0, or ν̄₊ < κ₋. Then the orders are*
> **½ + 1/κ₋ < j < ½ + 1/ν̄₊** *(no upper limit if ν̄₊ ≤ 0).*

- These are conditions on rays only. They are necessary for this method, not sufficient. Growing modes of finite number must be excluded separately.
- [IV] has ν̄₊ = χ ∈ (0.743κ, 0.757κ) at the strong generator (Definition `iv:Za4.2`). [V] has 0.02κ. Both satisfy the condition.

**Decision for closed Σ, Λ = 0.** The inequality contains only data of the tip. It does not contain the topology of Σ, the mean expansion, or Λ. So:
1. *A collapsing tip:* **yes, the same inequality holds,** because the region is the same region (Proposition 1). This is the accepted construction and not a second mechanism.
2. *A compact horizon:* **no.** There is no scaling decay. In the flat model α = 0 (4.5). In general Theorem A excludes openness for smooth extensions.
3. *An inner horizon at infinite time,* that is, a black hole in a closed universe that expands forever with Λ = 0: α = 0 is expected, so (4.4) fails for each j ≥ 1. Only C⁰ extendibility can be stable. [INFERENCE]
4. *Other noncompact horizons with α > 0:* α > 0 needs a contraction of scale toward the past end of the generators. By 3, table, this end is then a tip with finite affine length. I know of no vacuum example except the external family and the non-generic homothetic examples of this repository (EXACT_CATALOGUE.md). [INFERENCE]

**No independent open set at C² or square-integrable-connection level was found for Λ = 0.** This is a search result and not a proof of absence.

---

## 5. Positive Λ

- *Electrovacuum.* Near-extremal Reissner–Nordström–de Sitter: scalar perturbations have finite energy at the Cauchy horizon (Cardoso–Costa–Destounis–Hintz 1711.10502 [CITED, abstract]). Coupled gravitational and electromagnetic perturbations from smooth data can be extended "in an arbitrarily smooth way" for a large near-extremal black hole (Dias–Reall–Santos 1808.02895 [CITED, abstract]). Linear continuity at the horizon with exponential decay to a constant: Hintz–Vasy 1512.08004, Theorem 1.1 [CITED].
- *Vacuum Kerr–de Sitter, linear.* For every non-extremal Kerr–de Sitter black hole there are gravitational quasinormal modes with β = α/κ_− < ½ (Dias–Eperon–Reall–Santos 1801.09694, Section V [CITED]). The argument is geometric optics with numerical checks. So (4.4) fails for j = 1, and the H¹ formulation is respected at the linear level. Kerr–Newman–de Sitter violates it near extremality when the charge dominates (2611.09606 [CITED, abstract]).
- *Vacuum, C⁰, nonlinear.* Exterior stability near Schwarzschild–de Sitter with exponential decay is a theorem (Hintz–Vasy 1606.04014, Theorem 1.1 [CITED]). Dafermos–Luk, Section 1.6, say that this "in principle" combines with their Theorem 1 to refute the C⁰ formulation for Λ > 0 "unconditionally". They list two things to verify: the term Λ, and the match of the decay assumptions [CITED]. I found no paper that carries this out. Spatial sections S² × S¹ carry such data. **This is a second, independent candidate open set on a closed manifold, in the C⁰ class only.**
- *From the external release:* [V], `thm:closed-data`, covers every Λ, at high regularity. So for Λ > 0 the C² formulation in vacuum also fails if [V] is accepted.

---

## 6. Conclusion

### 6.1 (a) Candidate open sets

| candidate | setting | class of the extension | missing steps | independent of the external release |
|---|---|---|---|---|
| A. [V] `thm:closed-data` | every closed Σ, every Λ | vacuum, any prescribed finite regularity | none on paper. For us: check of the attraction theorem, or a kernel run of `multipleVacuumSingularities` | no |
| B. A with the interior of [I] | every closed Σ | smooth vacuum | the gluing must keep the launch ball of [I] and the horizon patch (1.3) | no |
| C. Kerr–de Sitter interior | S² × S¹, Λ > 0 | continuous metric; expected to have no square-integrable connection for generic data | Λ term in Dafermos–Luk; match of decay | yes |
| D. Kerr black hole glued into an expanding closed hyperbolic vacuum universe | Σ hyperbolic with a glued end, Λ = 0 | continuous metric | stability of the exterior up to infinite time in an expanding background; decay on the event horizon; the event-horizon version of Dafermos–Luk, which their Theorem 2 announces. No source found | yes |

### 6.2 (b) Exclusion

The class with a theorem is: **Λ = 0, Σ closed, smooth data, smooth Ricci-flat extension, nonempty compact (equivalently, compactly generated) Cauchy horizon. Such data are nowhere dense** (Theorem A). No wider class can contain all horizons, because candidate A is open.

### 6.3 Formulations of SCC for closed Σ

*Refuted, if [V] is accepted:* "generic" in the sense of open dense or residual, in H^J × H^{J−1} with J large, or in the C^∞ topology, for these classes of extension: C⁰, C⁰ with L² connection, Lipschitz, C², and C^k for each finite k. For given k take J large; the C^∞ topology is finer, and smooth data are dense in the open set.
*Not refuted by [V] alone:* inextendibility by C^∞ metrics. Candidate B would refute it.

*Surviving, ranked from the most to the least supported:*
1. **SCC for compact Cauchy horizons.** For generic smooth data on closed Σ, Λ = 0, no smooth Ricci-flat extension has a compact Cauchy horizon. Theorem A. Closed.
2. **SCC in symmetric classes.** For example, generic T³ Gowdy data. The external data have no symmetry. Reviewed theorems of this repository and of Ringström.
3. **Local SCC: some open set of data has only inextendible developments.** No known example conflicts with it. For vacuum in 3 + 1 dimensions without symmetry it is not proved for continuous extensions; OPEN_SET_BKL.md has a conditional result for most observers.
4. **Generic structure of the horizon.** For generic smooth data on closed Σ, each extension of class C² has a Cauchy horizon whose generators leave every compact set to the past and are past incomplete there, with unbounded curvature in the past of each horizon point. So determinism fails only in the future of a singular tip. This agrees with all known examples. No method is known. It needs at least: trapped generators in noncompact horizons (open), and a C² or stronger form of the blueshift instability at i⁺.
5. **SCC for rough data.** Genericity in a topology of low order, below ½ + 1/κ₋ for every tip. Rays show growth there, as with Christodoulou's perturbations of bounded variation in the scalar model. But [V] says: "We infer no instability among vacuum constraint data" (lines 509–511). The tip with the largest κ₋ gives the strongest condition on the order. If κ₋ near 1 occurs, the order must be near 3/2, which is scaling-critical. [INFERENCE] Least supported.

**The strongest closed-universe statement without a restriction on the data that survives all known examples is number 4 (a proposal, not a theorem). The strongest one with a proof is number 1.**

### 6.4 Actions for the campaign

1. Run the kernel check for `multipleVacuumSingularities`, or wait for a third party. It decides the closed case directly. It has more value than a new gluing argument at finite regularity.
2. Add the closed case to README.md, CHECK_OPENAI_COLLAPSE.md, and ESTABLISHED_2.md. All three describe the claim as a statement on ℝ³. I did not edit them.
3. Limit the other run to what [V] does not contain: the C^∞ extension on closed Σ (candidate B).
4. Replace "generic data" in the closed SCC target by "generic data in a stated open set", or adopt formulation 4.

---

## 7. Weak points

1. Everything in Section 1 depends on the attraction theorem of [V]. I read its statement and use, not its proof.
2. I read a few percent of the papers. Rates are quoted from the lines given.
3. The comparison of (4.3) with (4.4) is a comparison of leading exponents. It is not a nonlinear theorem.
4. Theorem A is taken from DEGENERATE.md and astra/ROUND9_COMPACT.md. README.md lists it as not reviewed. I compared its inputs with the sources and did not re-prove it.
5. Sources not opened: Moncrief 1984; Isenberg–Moncrief 1985; Hawking–Ellis; Sbierski; Ringström 2009; Chruściel–Isenberg–Moncrief 1990. They are quoted through the files and papers named.
6. Abstract only: 1406.6194, 1501.04598, 1711.10502, 1808.02895, 2001.11156, 2603.17911, 2611.09606.
7. *Search:* four web queries (Kerr–de Sitter SCC in vacuum; black holes in closed expanding vacuum; noncompact Cauchy horizons with compact Cauchy surface; reviews of the external release). No result gave an independent open set, and no review of the closed case was found.

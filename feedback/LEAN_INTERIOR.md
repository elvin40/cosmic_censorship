# Lean formalization of the abstract part of Theorem 3 (2026-12-30)

Source: INTERIOR_PROOF.md, Sections 4.3 and 5.2–5.5, and REVIEW_INTERIOR_PROOF.md. Code: `lean/Interior/`.

## 1. Result

- 1.1 Existence, uniqueness, Lipschitz dependence, and the graph statement of Theorem 3 are proved in Lean **as consequences of a list of hypotheses** (Section 3). There is no `sorry`, no added axiom, and no `native_decide`. `#print axioms` gives only `propext`, `Classical.choice`, `Quot.sound` for each main theorem.
- 1.2 No topological hypothesis remains. Mathlib has no Brouwer theorem and no degree. I proved Brouwer's fixed point theorem from Mathlib.
- 1.3 **No step of Sections 5.3–5.5 fails.** The findings in Section 4 are omissions and simplifications. None changes the theorem.
- 1.4 **What Lean does not check:** that the Einstein–scalar half-period map satisfies the hypotheses. All of Sections 2–4 and 5.2 of the text, and the proofs of (5.8) and (5.9), are outside Lean.
- 1.5 *Plain meaning.* If the listed estimates are true, then the nonlinear conclusion is true. An error can now only be in the estimates, or in a mismatch between the estimates and their Lean form.

## 2. Files

Build: `cd lean && LEAN_NUM_THREADS=2 lake build Interior`. Output: `lean/Interior/build.log` (last build).

| file | lines | content |
|---|---|---|
| `Statement.lean` | 144 | **Read this one.** Objects, hypotheses with equation numbers, statements. No proofs |
| `Steps.lean` | 340 | one-step estimates (5.6), cone condition, growth lemmas |
| `Selection.lean` | 124 | selection of b (5.4) from Brouwer's fixed point theorem |
| `Main.lean` | 462 | bootstrap 5.3, continuity in b, the three theorems |
| `Brouwer.lean` | 392 | Brouwer's theorem (Milnor–Rogers proof, by change of variables) |
| `Theorems.lean` | 18 | final theorems `existence`, `lipschitz`, `graph` |
| `Example.lean` | 154 | F(p,q) = (2p+q², q/8), r = 1/2, satisfies all hypotheses. So they are consistent |
| `Audit.lean` | 11 | axiom check |

I added one `[[lean_lib]]` entry, `Interior`, to `lean/lakefile.toml`. No other existing file was changed. `lean/PLAN.md` did not exist.

**Model.** One normed space Y = X^k. The norms of X^{k−1} and X^{k−2} are seminorms on Y. Completeness is not needed. F is a total function, but every hypothesis on it is restricted to ‖u‖ ≤ ε₁. The conclusion says that all iterates stay in this ball, so junk values are never used.

**Statements proved.**
- `Existence`: there are ε₀ > 0 and K such that for f ∈ Z, Pf = 0, ‖f‖ ≤ ε₀, there is b ∈ E with |b| ≤ K‖f‖², and for all n: u_n ∈ {𝒞 = 0}, ‖u_n‖ ≤ ε₁, ‖u_n‖ ≤ K‖f‖rⁿ.
- `Lipschitz`: for each K there are ε₀, L such that two decaying orbits with data of size ≤ ε ≤ ε₀ satisfy |b−b′| ≤ L ε ‖f−f′‖_{k−1}. This is the stronger form of the review (5.4 there). f = f′ gives uniqueness.
- `Graph`: there is a function β with these bounds such that a small u ∈ {𝒞 = 0} with Πu = f+b decays (‖u_n‖ ≤ K‖f‖rⁿ, K ≥ K₀ fixed) if and only if b = β(f).

## 3. The trust base: hypotheses

All constants are one common C, and all radii are one common ε₁. They may depend on n₀, k, ρ.

| Lean field | content | source |
|---|---|---|
| `r_pos, r_lt, C_nonneg, ε₁_pos` | 0 < r < 1, C ≥ 0, ε₁ > 0 | r = ρ^{n₀} |
| `low_le` | ‖u‖_{k−1} ≤ ‖u‖_k | norms |
| `Pr_idem, Pr_low` | Π² = Π, bounded on X^{k−1} | Lemmas 4.1, 4.2 |
| `S_low, S_Z` | Σ bounded on X^{k−1}, ΣZ ⊂ Z | 4.1, 5.2 |
| `e_norm, e_Z, P_e, P_low, P_S` | E ⊂ Z, P bounded, P = 1 on E, PΣ = ΣP **on Z** | Theorem 2, 5.2 |
| `contract, expand` | ‖Σ(1−P)z‖ ≤ (r/4)‖z‖ on Z, |Σp| ≥ 4r|p| on E | (5.2) |
| **`top`** | ‖F(u)‖_k ≤ (r/4)‖u‖_k+C‖u‖_{k−1} | (5.3), Props. 3.1, 3.3 |
| `quad` | ‖F(u)−Σu‖_{k−1} ≤ C‖u‖_{k−1}‖u‖_k | (5.4) |
| `cont` | F continuous in the X^{k−1} norm on the ball | (5.5) |
| `M_zero, M_inv` | 𝒞(0) = 0, F preserves {𝒞 = 0} | Lemma 2.1 |
| `Psi_M, Pr_Psi, Psi_quad` | chart Ψ | Lemma 4.2 |
| `tangent` | two-point form of (4.1), level k−1 | (4.1) |

For uniqueness only (`DiffHyp`, k ≥ 6, the same n₀): the same linear facts on X^{k−2}, (4.1) at level k−2, **(5.8)**, and **(5.9)**. For the graph statement only (`ChartHyp`): Π bounded on X^k, and u = Ψ(Πu) for small u with 𝒞(u) = 0.

Outside Lean, but part of Theorem 3: the passage from steps n to all times τ (uses (2.5)), and "the solution solves the Einstein–scalar equations" (Lemma 2.1).

## 4. Findings about the informal proof

No finding is fatal. Findings 4.1–4.4 should be repaired in the text.

- **4.1 P and E do not match off Z (statement).** 5.1 defines E inside Z and P as the spectral projection of S on the whole space. Then ran P is larger than E if there are growing modes that violate the constraints or the gauge. The text handles this in 5.2 (E = PZ). But the short form "P is a projection onto E, commutes with Σ, and ‖Σ(1−P)‖ ≤ r/4 on X^{k−1}" (the form in my task) can be false. The correct hypothesis is on Z only, and it is sufficient. Lean uses this form.
- **4.2 The case f = 0.** 5.4 divides by δ_* = ε^{3/2}, which is 0 for ε = ‖f‖ = 0. This case must be separate: b = 0, and the orbit is 0. Trivial.
- **4.3 Continuity of π_n in b is not fully justified.** The text cites (5.5) only. It also needs that b ↦ Ψ(f+b) is continuous in X^{k−1}. This follows from smoothness of Ψ. Lean derives it from the two-point form of (4.1). So hypothesis (H5) of the task, with the one-point form only, is not sufficient as written.
- **4.4 Graph statement (5.1 (ii), last sentence).** It is correct only with a fixed constant K ≥ K₀ in (5.1), and with ε = ‖(1−P)Πu‖_k. The review says the first part (5.5 there). The size of the neighborhood depends on K. The proof also uses that Π is bounded on X^k and that small u in {𝒞 = 0} are Ψ(Πu).
- **4.5 Unstated uses.** (5.6) uses that Π and Σ are bounded on X^{k−1}. 5.5 uses that Π, Σ, P are bounded on X^{k−2}. Both follow from Sections 3 and 4.
- **4.6 The choice δ_* = ε^{3/2} is not needed.** δ_* = ε works: the error in (5.7) is then O(ε). The bound |b| ≤ Cε² comes from the last step in any case.
- **4.7 Degree theory is not needed.** Induction claim: for each continuous φ from 𝒦_n into the ball of radius δ_*rⁿ there is b ∈ 𝒦_n with p_n(b) = φ(b). The case n = 0 is Brouwer's fixed point theorem. The step uses Tietze's theorem and Σ^{-1}. It works with error 3 in place of 1/2 in (5.7).
- **4.8 The series for b is not needed.** A growth argument gives |b| ≤ Cε² and |b−b′| ≤ Cε‖f−f′‖_{k−1}.
- **4.9 Constants in 5.5.** The text has M_{n+1} ≤ (r/2)M_n+(r/8)|a_n|. Lean gets 3r/8, as the review does. The condition Cε/η ≤ r follows from the other one. The condition ηC₅ ≤ 1/2 is not needed, because the stronger estimate has a factor ε.

**Points tested that hold.**
- Order of quantifiers: n₀ first (so r, C, ε₁), then A, A′, then ε₀, then f, then b. In (ii), η depends on C and r only, and ε₀′ depends on C′. This order is correct.
- (i) and (ii) use different n₀ ("Enlarge n₀"). This is harmless on paper, since (5.1) holds for all τ. The Lean graph theorem uses one n₀ for both, so the enlarged n₀ must be used in all hypotheses.
- All iterates stay in the domain of F: this needs A′ε ≤ ε₁ only.
- r^{2j} ≤ r^j is used only with r < 1.
- The Lean proof uses ε₀ no larger than about r/(K₁A′), with A′ ≥ 16C/r and K₁ = (1+C)(C³+C²). So for C ≥ 1 it is at most of order r²/C⁵. **The proof gives a very small ε₀ when n₀ is large.** This does not affect the theorem.

## 5. The topological lemma

- 5.1 The only lemma needed is `Interior.BrouwerProperty E`: a continuous map of a closed ball of a finite-dimensional normed space into itself has a fixed point. `Main.lean` takes it as an explicit argument. `Brouwer.lean` proves it, and `Theorems.lean` combines both.
- 5.2 Mathlib (pinned version, 2026-12-27) does not contain it. I searched the source for "Brouwer", "no retraction", and "Sperner". A Mathlib pull request on invariance of domain via Brouwer (36770) is open, according to LEAN_LIBRARIES.md.
- 5.3 TauCeti states exactly this lemma: `TauCeti.brouwerFixedPoint_compactConvex_continuousOn` in `TauCeti/AlgebraicTopology/Singular/BrouwerFixedPoint.lean`. It covers a nonempty compact convex set, `ContinuousOn f C`, and `MapsTo f C C`. I read the statement on GitHub. I did not build or audit it.
- 5.4 *Cost of an import.* The repository size is about 2.1 GB (GitHub API). The file imports other TauCeti modules on singular homology, which must be built or taken from a cache. Its Mathlib revision must agree with ours. It would replace 392 lines that already build. **I recommend no import for this purpose.** TauCeti can be useful for Section 6.

## 6. What remains

### 6.1 In the abstract part
Nothing in Theorem 3 (i), (ii). Not formalized: Theorem 4 step 4 (selection with parameters θ in place of b). It needs a version of the selection lemma with a different start. I expect 200–400 lines.

### 6.2 The analytic hypotheses
The sizes are my rough judgments in lines of Lean, not measurements. They assume that TauCeti's library files are usable, which nobody here has tested. "Missing" follows LEAN_LIBRARIES.md, which is a survey of documentation.

| block | hypotheses | what is missing | rough size |
|---|---|---|---|
| (a) Riesz projections, X^k and X^{k−1} together | `P_*`, `contract`, `expand` from Theorem 2 | Nussbaum formula, or a direct argument; comparison of two levels | 1,500–4,000 |
| (b) constraint chart (Section 4) | `Pr_*`, `Psi_*`, `tangent` | linearized constraint map, elliptic system on a ball, finite-type argument | 8,000–20,000 |
| (c) quasilinear local existence and energy estimates (2.5) | F exists; `quad`, `cont`, (5.8) | Kato / Hughes–Kato–Marsden theorem; the energy inequality exists in part | 15,000–40,000 |
| (d) reduced Einstein equations, gauge propagation | `M_inv` | wave gauge, Lemma 2.1 | 5,000–15,000 |
| (e) **high frequencies** (Section 3) | **`top`, (5.9)**, input of (a) | defect measures for systems, Coifman–Meyer commutator, propagation with C¹ coefficients | 20,000–50,000 |
| (f) solution 1 and Theorem 1 | background, j ≥ 0.088 | Reiterer–Trubowitz theorem (computer-assisted). Realistically it stays a hypothesis | not estimated |

- 6.2.1 Sum without (f): about 50,000–130,000 lines. The uncertainty is at least a factor of 3.
- 6.2.2 *Measured reference.* This round is 1,645 lines. The abstract part and Brouwer's theorem are elementary compared with (b)–(e). Do not extrapolate the speed of this round to those blocks.
- 6.2.3 *Recommended order.* First (a), as an abstract statement: "a bound for ‖Sⁿ‖_ess and the two-level estimate imply `contract` and `expand` for some n₀". It is pure functional analysis, needs no PDE, and removes about 5 hypotheses. Next, an abstract form of Lemma 4.2 from a bounded right inverse (implicit function theorem, in Mathlib); I expect 300–800 lines, and it reduces the `Psi_*` and `tangent` fields to "𝒞 is C² and has a right inverse on each level".

## 7. How to check without reading proofs
1. Read `Statement.lean` and compare each hypothesis with the cited equation.
2. Run the build. `Audit.lean` prints the axioms.
3. Ask a specialist for the two bold hypotheses first: `top` (5.3) and (5.9). They carry the microlocal argument of Section 3.

---

# Second section: round 2 (2026-12-30, later the same day)

Sections 1–7 above describe round 1. Two details changed since: the condition r < 1 is no longer a field of `Hyp`. It is a separate argument of `existence`, `lipschitz`, and `graph`. Line counts are updated in 13.

## 8. Result of round 2

There is no `sorry`, no added axiom, and no `native_decide`. `Audit.lean` lists 23 theorems, and each uses only `propext`, `Classical.choice`, `Quot.sound`.

| piece | theorem in Lean | file |
|---|---|---|
| 1(a) spectral splitting (5.2) | `exists_split`, `Split.intertwine`, `Split.eventually_52` | `Riesz.lean`, `Splitting.lean`, `Hilbert.lean` |
| 1(b) chart and (4.1) | `chart`, `tangent_lower` | `Chart.lean` |
| 1(a)+(b) combined | `reduced_hyps`, `reduced_main`: Theorem 3 from a shorter list | `Levels.lean`, `Levels2.lean` |
| 2 Theorem A | `two_orbits`, `theoremA`, `theoremA_bounded` | `TheoremA.lean` |
| 3 Theorem 4, step 4 | `theorem4`, `selection_param` | `Theorem4.lean`, `Selection.lean` |
| consistency | the reduced list holds for Φ(u) = 2u+u², 0 < ρ < 2; `theoremA_bounded` applies to F(u) = 8u+u², r = 1 | `Example2.lean` |

`ParamHyp` of piece 3 has no example yet.

*Plain meaning.* The abstract spectral theory and the constraint chart are no longer assumptions. What is left are estimates for the equations, plus facts on Sobolev spaces.

## 9. The hypothesis list after round 2

For Theorem 3 (`Reduced`, `Reduced₂`). Each constant may depend on n.

| no. | hypothesis | source | kind |
|---|---|---|---|
| 1 | X^k, X^{k−1}, X^{k−2} are Hilbert spaces; the inclusions are injective, norm ≤ 1, and compact (for the lowest level: compact into X^{k−3}) | Rellich | standard |
| 2 | S and Π act on each level and commute with the inclusions; S maps Z to Z | 4.1 | standard, given the equations |
| 3 | **linear two-level estimate**: for one n ≥ 1 and some a < ρⁿ, ‖Sⁿz‖_j ≤ a‖z‖_j+C‖z‖_{j−1} on Z, for j = k, k−1, k−2 | (3.6), linear | **microlocal** |
| 4 | no multiplier of modulus ρ, for S on Z, on each level | choice of ρ | open condition on ρ |
| 5 | 𝒞 is C² at 0 on each level, 𝒞(0) = 0, D𝒞(0)R = 1 with bounded R, compatible with the inclusions | 4.1, Lemma 4.1 | elliptic theory |
| 6 | **nonlinear top estimate** for all large n: ‖Φⁿu‖_k ≤ (ρⁿ/4)‖u‖_k+C‖u‖_{k−1} for small u | (5.3) | **microlocal, quasilinear** |
| 7 | ‖Φⁿu−Sⁿu‖_{k−1} ≤ C‖u‖_{k−1}‖u‖_k for small u | (5.4) | energy estimate |
| 8 | Φⁿ is continuous in the X^{k−1} norm on a small ball | (5.5) | energy estimate |
| 9 | Φⁿ preserves {𝒞 = 0} for small data | Lemma 2.1 | gauge propagation |
| 10 | uniqueness only: (5.8) | (5.8) | energy estimate |
| 11 | uniqueness only: **(5.9)**, for all large n | (5.9) | **microlocal, quasilinear** |

Removed from the list of round 1: all fields on P and E, (5.2), the chart Ψ with its three properties, both forms of (4.1), and u = Ψ(Πu).

For Theorem A in addition (`Family`, `ClosedHyp`): the data u₀(θ;Ψ(z)) satisfy the constraints; the two estimates that follow from NEXT (3.1); independence of the E-component of Y and of the parameter directions; continuity of u₀ into X^{k−1}; closed balls of X^k are closed in X^{k−1}. For Theorem 4 in addition (`ParamHyp`): size, continuity in θ, and PΠu₀(θ) = 𝖫θ+O(‖f‖+(‖θ‖+‖f‖)²) with 𝖫 invertible.

## 10. Findings, piece 1

**Mathlib gaps.** Mathlib has no Riesz projection, no essential spectrum, no Nussbaum formula, and no normed complexification of a real Hilbert space. **None of them is left as a hypothesis.** I went around them:
- P is defined by a circle integral of the resolvent. P² = P, uniqueness, and commutation follow from growth rates. No double contour integral is needed.
- The circle |z| = ρ is in the resolvent set by the Fredholm alternative for compact operators (in Mathlib), applied to Sⁿ = compact + small.
- The complexification of a Hilbert space is built in `Hilbert.lean`. P is real because it commutes with conjugation.

**On the text.**
- 10.1 *Nussbaum's formula is not needed.* Neither is the essential spectral radius. One power n with a_n < ρⁿ is sufficient. So the source in 1.4 (D), quoted from memory, can be dropped for Theorem 3.
- 10.2 *"P preserves Z" (5.2) is not needed.* The estimate (3.6) restricts to Z. So one can apply the splitting to S on Z directly. Then P is a projection onto E, and finding 4.1 of round 1 disappears. Also, only multipliers **in Z** must avoid the circle |z| = ρ. The text asks it for all of S.
- 10.3 *Agreement on two levels (3.6)* holds for any bounded map B with BS = S′B. The density of X^k in X^{k−1} and the equality of the ranges are not used.
- 10.4 *Levels.* For uniqueness, (3.6) is needed in linear form at level k−2, with X^{k−3} as weak norm. The text covers this ("for the linear map … all k ≥ 1"). It should be said in 5.5.
- 10.5 *Chart.* The two-point form of (4.1) needs only that 𝒞 is C² and that R is bounded. It does not need Ψ. The sentence "the same map has these properties at each level" in Lemma 4.2 is not needed.
- 10.6 No step failed.

## 11. Findings, piece 2 (Theorem A)

I found 11.1 before I read REVIEW_NEXT_INTERIOR.md. That report makes the same point in its 1.2 and 1.3, and it says that the Lean theorem of round 1 does not cover the repaired version. `theoremA_bounded` covers it now, up to 11.4.

- **11.1 The set 𝒮(ε) prescribes a rate.** For ρ < 1 the proof uses only that Y has a component in E, that is, multipliers of modulus > ρ. It never uses that Y grows. So for ρ < 1 the theorem says "almost no perturbation converges **at the rate ρⁿ**". The headline "the data whose solution converges to solution 1" does not follow. *Repair, proved in Lean:* use a splitting radius ρ ≥ 1. Then r ≥ 1, and the theorem covers **all data whose orbit stays in the ν-ball for all time**, with no convergence and no rate. This version uses that Y grows. The cone argument of 5.5 does not need r < 1.
- 11.2 *The constant C′ is not needed.* Also for r < 1, ν₀ does not depend on the constant B in ‖u_n‖ ≤ Brⁿ. Only sup_n‖u_n‖ ≤ ν matters. For the union over all B the line statement still holds; closedness is proved for each fixed B.
- 11.3 *Smallness of θ is essential in the proof.* The error in (3.1) is O(ν(|h|+|θ−θ′|)), so it is absorbed only for small ν. The referee gives a counterexample for large parameters. The summary 0.1 of NEXT_INTERIOR.md must say "small parameters, small neighborhood".
- **11.4 The symmetry parameters when ρ ≥ 1.** The transversality hypothesis needs the parameter directions to be independent in E. The modes 𝖲 and 𝖢 have |z| = 1. So for ρ ≥ 1 they are not in E, and σ, c_φ cannot be parameters in `Family`. They must be removed first by the exact symmetry (scaling and shift commute with Φ up to sign). This step is easy on paper and is **not in Lean**. For ρ < 1 there is no such problem.
- 11.5 *The direction does not have to lie in E.* Only its component y₀ = PΠY matters, with y₀ independent of the parameter directions. This supports the referee's extension to Gaussian noise (5.3 there). The Gaussian statement itself is not formalized.
- 11.6 *The bound (3.2) can be replaced* by ‖PΠ(u−u′)‖ ≤ Lν‖u−u′‖_{k−1} (`two_orbits`). Then the choice of ν before ε in the proof of (i) is not needed.
- 11.7 *Closedness* needs two facts that the text uses in one line each: u₀(θ;x) is jointly continuous into X^{k−1}, and closed balls of X^k are closed in X^{k−1}.
- 11.8 *Entire line.* "At most once" holds for the entire line only because the set lies in a small ball by definition. Nothing is said on data outside.
- 11.9 *Coordinates.* Lean confirms where the general class of coordinates fails: the hypothesis `indep` is false if the parameter directions have a part outside E of the same size.

**Measure theory.** Mathlib has no shy (Haar-null) sets. `Shy` is defined in `TheoremA.lean` (compactly supported probability measure, all translates null) and is proved for the set, with the segment [0,1]Y as probe. The general theory (countable unions, invariance) is not proved and not used. Theorem A (iii) is `LineThin.random`: if the conditional law of p given z′ has no atoms, the event has probability zero.

## 12. Findings, piece 3 (Theorem 4, step 4)

- 12.1 The step is correct. It is proved with Brouwer's fixed point theorem in place of the degree.
- **12.2 The remark 4.6 of round 1 (δ_\* = ε works) does not carry over to Theorem 4.** The radius C₀ε of the parameter ball must exceed ‖𝖫⁻¹‖(δ_\*+O(ε)), and the size of the data depends on C₀. With δ_\* equal to the size of the data, the choice of constants is circular. So δ_\* must be small compared with the data. The text's ε^{3/2} is a correct choice. Lean uses δ_\* = ‖f‖ and data of size N‖f‖.
- 12.3 f does not need Pf = 0. The case f = 0 is again separate.
- 12.4 (M′) enters only through the invertibility of 𝖫. Steps 1 and 2 of 7.2 (wave map coordinates, regularity) are hypotheses. The conclusion is in the changed coordinates; the translation back is not in Lean.
- 12.5 Length: 253 lines, plus about 40 added to `Selection.lean`. The estimate was 200–400.

## 13. Cost

- 13.1 The two rounds produced 3,960 lines.
- 13.4 Clock time: about one hour for both rounds.

## 14. What remains

- 14.1 Abstract part: removal of σ, c_φ by exact symmetry for ρ ≥ 1 (11.4), the Gaussian statement, and an example for `ParamHyp`. I expect 100–300 lines each at most.
- 14.2 A derivation of hypotheses 7, 8, and 10 for Φⁿ from the case n = 1. This is probably possible with small changes; I did not try it.
- 14.3 In the table of 6.2: block (a) is done. Of block (b), the abstract part is done. The elliptic system, the finite-type argument (Lemma 4.1), and the C² property of 𝒞 remain.
- 14.4 The trust base now rests mainly on hypotheses 3, 6, and 11 (Section 3 of the text) and on quasilinear local existence. A specialist should check these first.

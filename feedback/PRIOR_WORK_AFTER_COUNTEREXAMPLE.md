# Prior work and current responses after the claimed vacuum counterexample (2027-01-01)

**Link to WCC/SCC:** this search decides which corrected statements of weak cosmic censorship (WCC) are new, which are already taken, and which are already refuted. It covers strong censorship (SCC) only where a source treats both.

**Result:** no preprint found up to 2027-01-01 states or proves a corrected WCC in vacuum. The claimed counterexample goes further than its headline.
- Paper VI of family 390 also claims, on open sets of smooth vacuum data, a black hole with incomplete null infinity, and trapped spheres on the data slice with incomplete null infinity. So "a trapped surface implies complete null infinity" and "a black hole implies complete null infinity" are both claimed false in vacuum, generically.
- The threshold statement between visible singularity and black hole is taken. Paper VI, Theorem A states it, and a formal Lean statement `twoThresholds` exists.
- Three groups report a successful independent replay of the Lean theorem `cosmicCensorship`. No expert has confirmed or refuted the papers. No mathematical error has been reported.
- The best theorem of the form "these vacuum data have complete null infinity", without symmetry, is the stability of subextremal Kerr for |a| < M, for data near Kerr (Hintz; Szeftel; both preprints of 2026).

**Implication:** a corrected WCC must not use a bare trapped surface or a bare black hole as its hypothesis. Four directions show no prior statement in this search: a condition on the event horizon, a condition that all incompleteness lies behind trapped surfaces, a genericity notion of low differentiability, and "complete null infinity implies bounded visible curvature" for generic data. This area is two days old, so "not found" can change quickly.

**Verdict: neutral.** Good: the useful corrected statements appear free. Bad: the two most natural ones are already claimed false, and the threshold picture is already claimed.

One reader (AI), one session. "Claimed" means: stated in family 390 and not verified here.

Marks: **[R]** = read in source (the statement, not the proof). **[A]** = from the abstract or a secondary source. **[I]** = my inference. Theorem numbers of Paper VI follow `CORRECTED_WCC_STATEMENTS.md`; the source labels are given too. All papers of family 390 were read at commit a2bbc6fd79.

---

## 1. Main table: formulations of WCC

| no. | formulation | source | status against the OpenAI claim | already proved in which cases | taken by whom | mark |
|---|---|---|---|---|---|---|
| 1 | Generic asymptotically flat data have complete null infinity, tested by incoming generators of D⁺(B) with free domain B | Christodoulou 1999, Class. Quantum Grav. 16, p. A26 | **Refuted, if correct**, for relatively compact enclosures, and for every large source region. One case stays open: a small source with unbounded enclosures. Paper VI, Corollary 10.8 (`cor:twofront`) | spherical symmetry: scalar field (Christodoulou), charged scalar field (An–Tan) | Christodoulou | original not opened (paywall); wording from Landsman 2205.01680, footnote 80, and from Paper I [A]; Corollary 10.8 [R] |
| 2 | Same conclusion, tested by transversal rays launched along one outgoing cone: A(p(s)) → ∞ | Shlapentokh-Rothman, C. R. Mécanique 353 (2025), Definition 1.2, Conjecture 5, p. 383 | **Refuted, if correct**, for topologies of high order. Paper I states one limit: openness in its weighted Sobolev subspace gives no conclusion on density in the full little-o class | as no. 1 | Shlapentokh-Rothman | [R] |
| 3 | Trapped surface conjecture: generically, if a terminal past set (TIP) has a trace with compact closure K, then D(U) contains a closed trapped surface for every open U ⊃ K | Christodoulou 1999; restated by Li–Liu, arXiv:1710.02422, p. 5 | **Refuted, if correct.** Paper I, Theorem A (1): no closed weakly future-trapped surface exists, and the singular end is present. That the trace of the end has compact closure is [I] | spherical scalar field | Christodoulou | restatement [R] |
| 4 | A closed trapped surface implies complete null infinity | open question in Li–Liu (footnote 1, p. 4) and Li–Li–Zhu, arXiv:2609.23357, p. 3 | **Refuted, if correct**, on an open set (Section 2.2) | spherical symmetry under hypotheses on the matter: Dafermos, gr-qc/0403032, Theorem 1; Kommemi, arXiv:1107.0949, Corollary 1.2 | spherical: Dafermos. Vacuum failure: OpenAI | [R] |
| 5 | A nonempty black hole region implies complete null infinity | spherical symmetry: Dafermos, Theorem 2 | **Refuted, if correct**, in the phase B < b < C of Paper VI, Theorem A (`thm:phase`) | spherical symmetry, same hypotheses | spherical: Dafermos. Vacuum failure: OpenAI | [R] |
| 6 | Generically the maximal development is asymptotically flat at null infinity with complete 𝓘⁺, for suitable matter | Wald 1997, gr-qc/9710068, Section 2, p. 4 | **Refuted, if correct** (vacuum is a special case) | see no. 1 | Wald | [R] |
| 7 | *Every* asymptotically flat datum on ℝ³ has a maximal development with complete 𝓘⁺ | Geroch–Horowitz 1979, pp. 285–286 | **Refuted, if correct.** Without genericity it already conflicts, at low regularity, with the vacuum examples of Section 4.5 | none | Geroch–Horowitz | original not opened; quoted in Landsman 2205.01680, p. 18 [A] |
| 8 | No future-inextendible causal curve has its past inside the past of a point of a chosen region N, with N = I⁻(𝓘⁺) or N = 𝓘⁺ | Landsman 2205.01680, Definition 3 (his reading of Penrose and of Geroch–Horowitz) | For N = I⁻(𝓘⁺) *inside* the maximal development it holds trivially, by global hyperbolicity [I]. **Refuted, if correct,** when 𝓘⁺ is taken in the extension of Paper V, where one event receives signals from all emitters and signals to infinity | not applicable | Penrose; Geroch–Horowitz | definition [R]; originals not opened |
| 9 | Penrose 1999: passage from incompleteness to a black hole needs WCC; he prefers a strong form without reference to infinity | J. Astrophys. Astron. 20, 233–248 | **Cannot be judged from the original.** The strong form (no locally naked singularity) is contradicted in any extension of Paper I [I] | none found | Penrose | full text not opened; Landsman footnote 75 [A] |
| 10 | Every trapped surface lies in the black hole region | Hawking–Ellis, Proposition 9.2.1; corrected by Claudel, gr-qc/0005031, Theorem 3.2, under asymptotic predictability, chronological consistency, and the null energy condition | **Not refuted.** Paper VI has all its trapped spheres in the black region, although null infinity is incomplete there | under Claudel's hypotheses. The form for incomplete 𝓘⁺ is claimed in Paper VI for its class | Hawking–Ellis; Claudel; OpenAI for its class | [R] for Claudel's statement |
| 11 | Penrose inequality with the minimal enclosing area: M_ADM ≥ (A_min(S)/16π)^{1/2} for a trapped S | Mars, arXiv:0906.5566, eq. (2) | **Not refuted.** It is a statement on initial data, independent of WCC (Mars, Section 1). But its heuristic derivation loses its premise. The analog for the *event horizon section* fails: the enclosing area exceeds any multiple of E² (Paper VI, Theorem 19.38, `thm:enclosure`) | see LIT.md 2.1 | Penrose; many | [R] |
| 12 | Hoop conjecture: a black hole forms if and only if a mass M is compacted to circumference ≤ 4πM in every direction | Thorne; Wald 1997, Section 4, p. 10 | **Cannot be judged.** Wald explains that mass and circumference are not defined in vacuum. Family 390 gives no circumference test in the parts read | numerical tests only, for example arXiv:2611.13266 (rotating dust) | Thorne | [R] in Wald |
| 13 | Final state conjecture: generic vacuum data disperse or settle to finitely many separating Kerr black holes | Penrose; Coley, arXiv:1807.08628, p. 17 | **Refuted, if correct**, as a generic statement, because it contains WCC. Coley's wording excludes naked singularities among the data, so a restricted form stays open | near Minkowski, near Kerr | Penrose | [A] |
| 14 | Kerr stability: data near subextremal Kerr have complete 𝓘⁺ and settle to a nearby Kerr solution | Szeftel, arXiv:2609.40068, Conjecture 1.1; DHRT, arXiv:2104.08222, Conjecture IV.1 | **Not affected** | Section 3 | proved (preprints) | [R] |
| 15 | Extremal Kerr lies on the vacuum black hole threshold | Kehle–Unger, arXiv:2402.10190, Conjecture 5 | **Not refuted** | analog in spherical Einstein–Maxwell–Vlasov: their Theorem 1 | Kehle–Unger | [R] |
| 16 | Quantum forms of censorship | Kumar, arXiv:2603.13957; "Cryptographic Censorship", arXiv:2402.03425; Hutchison (Section 2.3) | different theories; **not comparable** | not assessed | as listed | [A] |

---

## 2. Responses to the claim since 2026-12-30

### 2.1 State of the repository

- openai/math, last commit a2bbc6fd79, 2026-12-31T22:34Z. No later commit and no correction of family 390. The API lists only pull requests by the owners. So objections do not appear there. [R: unauthenticated API]
- The scope note `lean/docs/390.md` lists eight formal results for family 390. Four of them matter here: `CosmicCensorship`, `StableNakedSingularities`, `CauchyHorizonBranching`, and `BlackHoleFormation` ("Distinct thresholds for black hole formation and concealment"). [R]

### 2.2 What Paper VI already takes from a corrected WCC

Paper VI varies the strength b of a late incoming pulse, with thresholds B < C. [R: lines 200 to 275, Theorem A]

| phase | black region | last Bondi time | singular end | trapped surfaces |
|---|---|---|---|---|
| b ≤ B | empty | finite, every direction | visible from all directions | none |
| B < b < C | nonempty interior; horizon section areas finite but tend to ∞ | finite, every direction | visible from all directions | none just above B |
| b = C | nonempty; exterior settles to Kerr | +∞ | visible; arrivals tend to infinite time | not stated |
| b > C | nonempty; exterior settles to subextremal Kerr; area bounded by the final Kerr area | +∞ | hidden; the Kretschmann scalar is bounded on the visible region | strictly trapped spheres form |

- **Openness.** Each of the three strict phases persists on an open set of Cauchy data. [R: Corollary 19.2, `cor:refined-phase`]
- **Trapped spheres with incomplete null infinity.** Theorem 21.8 (`thm:comparison`) changes data only inside a black ball, just above B.
  - The new data have any prescribed number of strictly future-trapped spheres on ℝ³.
  - The visible region and 𝓘⁺ do not change, so the last Bondi time stays finite. [R]
  - The spheres persist under small changes of the data, in the class with h − h_m ∈ H^j_{−3/2} and k ∈ H^{j−1}_{−5/2}. Together with Proposition `prop:open-double` and Theorem `thm:exterior-preservation`, this gives an open set. [I, two steps]
  - The trapped spheres bound small balls. They do not enclose the visible singular end.
- **Formal version.** `twoThresholds` states the table for a line of pulses plus every small Schwartz perturbation. [R: `BlackHoleFormation.lean`, lines 1160 to 1243] It does not contain Theorem 21.8. I found no third-party kernel check of it.

### 2.3 Verification attempts, objections, and follow-ups

| date (UTC) | who | content | kind |
|---|---|---|---|
| 2027-01-01 | A. Vargo, [cosmic-censorship-validation](https://github.com/DigitalMeatbag/cosmic-censorship-validation), Zenodo 25859188 | replayed the unmodified challenge `CosmicCensorship` offline. Lean's kernel and Nanoda accept it. States that it is not a check of the definitions or of the papers | reported fact, with logs; not repeated here [R] |
| 2027-01-01 | Millillion, [lean-theorem-reports](https://github.com/Millillion/lean-theorem-reports/blob/main/cosmic-censorship/cosmic-censorship.md) (written by an AI) | ported to Lean 4.35.0; six checkers accept; a fake proof is rejected. An AI reader without context says that the statement contradicts WCC and SCC. Verdict: strong evidence, not final, because no expert has confirmed the meaning of the statement | reported fact plus AI judgment [R] |
| 2027-01-01 | PhysProof, [pull request 120](https://github.com/mischa-thisness/PhysProof/pull/120) | ported to Lean 4.37.0; build without error; kernel checked 503,978 statements; standard axioms only. The 732-page paper was not checked | reported fact, open pull request [R] |
| 2027-01-01 | FLORN, [openai-lean-time-bound](https://github.com/FLORN-AI/openai-lean-time-bound) | Lean check of one local estimate of Paper I, Section 2.1. No global claim | partial check [R] |
| 2027-01-01 | InauguralSystems, [pull request 30](https://github.com/InauguralSystems/math/pull/30) | 19 Lean deductions that *assume* the expansions of Paper VI, Theorem B | conditional follow-up [R] |
| 2027-01-01 | L. Hutchison, [alphaXiv 2701](https://www.alphaxiv.org/abs/2701.physical-cosmic-censorship-vacuum-singularities), [repository](https://github.com/lukehutch/no-naked-singularities) | argues that quantum effects prevent the scenario. It explicitly reports no mathematical error in the classical result. The word "refutation" in the repository refers only to physics | preprint, not assessed; no corrected classical conjecture [R: summary] |
| 2027-01-01 | J. Preskill, [post on X](https://x.com/preskill/status/2138807056434188412) | says that he is not completely sure, and that the result, if correct, seems to settle his 1997 bet with Hawking | opinion; quoted by a [news site](https://officechai.com/ai/an-openai-model-may-have-settled-a-30-year-old-bet-between-stephen-hawking-john-preskill-and-kip-thorne/); original not opened [A] |
| 2027-01-01 | H. Farmer, comment on [alphaXiv](https://www.alphaxiv.org/abs/2612.cosmic-censorship) | objects that the example is not physically reasonable | opinion [A] |
| 2027-01-01 | two review issues in lefttosolve2/open-math-agents ([425449](https://github.com/lefttosolve2/open-math-agents/issues/425449), [425452](https://github.com/lefttosolve2/open-math-agents/issues/425452)) | ask that WCC and SCC be recorded as negatively resolved after specialist review | catalog entry, no verification [R] |

Related preprints that are not responses:
- **S. Zhang, [smooth-vacuum-naked-singularity](https://github.com/SRestia/smooth-vacuum-naked-singularity), Zenodo 25821021, 2026-12-31.** Claims one smooth, complete, strongly asymptotically flat vacuum datum on ℝ³ with incomplete null infinity in the sense of row 2. It replaces massless Vlasov matter by wave packets, as family 390 does. It makes no claim on genericity. AI-assisted and not refereed. If correct, it supports the existence part, not the stability part. [R: README; the Zenodo record could not be opened]
- **J. Wen, Zenodo 25726432, 2026-12-29.** Local vacuum approximation of massless Vlasov solutions without symmetry. [A: cited by Zhang; record not opened]

**Not found:** any statement by Christodoulou, Dafermos, Rodnianski, Klainerman, Luk, Szeftel, Shlapentokh-Rothman, An, Kehle, Unger, Choptuik, Gundlach, or Penrose. Nor any reported gap, sign error, or mismatch between the Lean definitions and the conjectures.

---

## 3. Best theorems "these vacuum data have complete null infinity", without symmetry

| data | conclusion | source | mark |
|---|---|---|---|
| near Minkowski data, strongly asymptotically flat | geodesically complete, no black hole | Christodoulou–Klainerman 1993 | cited in Shlapentokh-Rothman 2025 and Paper I [A] |
| **near Kerr(a₀,m₀) for every \|a₀\| < m₀, with g − g_Kerr = O(ε₀ r^{−3/2−δ}), δ > 0** | complete 𝓘⁺; converges in J⁻(𝓘⁺) to a nearby Kerr solution | **Szeftel, arXiv:2609.40068v2, Theorem 1.2** (rough version), Theorem 1.4 (precise). It uses companion preprints with Ma, and the earlier series by Klainerman, Szeftel, Giorgi, and Shen | [R] |
| near Kerr for every \|a₀\| < m₀; finite expansion r^{−z}(log r)^k, z > 1, plus remainder O(r^{−3−ε}) | settles to a nearby Kerr solution at rate t^{−2−ε} in compact regions | Hintz, arXiv:2606.28253v2, Theorems 1.1 and 13.1 | abstract and Theorem 1.1 [R] |
| near Kerr, \|a\| ≪ m | complete 𝓘⁺ | Klainerman–Szeftel, arXiv:2104.11857, Theorem 1.2.1, and companions | [R] |
| near Schwarzschild | complete 𝓘⁺; convergence to Schwarzschild on a codimension-3 set | DHRT, arXiv:2104.08222, Theorem I.3.1 | abstract and introduction [R] |
| large "admissible" short-pulse data, open conditions | forms a slowly rotating Kerr black hole with complete apparent horizon; complete 𝓘⁺ | An–He, arXiv:2505.11399, Theorem 1.1 and p. 77 | [R] |
| examples on ℝ³ with no trapped surface in the data | trapped surface forms; complete 𝓘⁺ | Li–Mei, arXiv:2005.01249, Main Theorem | [R] |
| examples on ℝ³, regularity H^{7/2−} × H^{5/2−} | exactly Kerr after some advanced time, \|a\|/M ≤ a₀ small | Kehle–Unger, arXiv:2304.08455, Corollary 1 | [R] |
| one example on ℝ³, same regularity | final state is exactly extremal Kerr | Czimek, arXiv:2610.35836, Theorem B | [R] |
| open set of incoming pulses, b > C | complete 𝓘⁺; subextremal Kerr; visible Kretschmann scalar bounded; singular end hidden | Paper VI, Theorem A | [R], claimed |

Points:
- **Every theorem of this type controls the whole exterior.** The data are near Kerr there, or are built so that the exterior is near Kerr. None starts from a trapped surface alone, and none uses a named norm that is large without such structure. [I]
- **The gap was known.** Li–Liu (2017) write that beyond spherical symmetry nothing is known on the relation between a trapped surface and complete null infinity. Li–Li–Zhu (September 2026) repeat this. [R]
- **Dafermos's hypotheses** for the spherical theorem: nonnegative null components of the energy tensor, no anti-trapped surface initially, and no first singularity from a non-trapped point away from the center. The last one is the restrictive one. In the vacuum example the visible singular end lies outside all trapped surfaces. [R for the hypotheses; the comparison is I]

---

## 4. Formulations and constructions in the literature

### 4.1 Christodoulou 1999
- Let B₀ be a compact region whose outgoing front has complete generators. 𝓘⁺ is complete if for every s > 0 there is B ⊃ B₀ such that every generator of ∂D⁺(B) has affine length at least s after the front of B₀. The initial tangent is T − N. [A: Landsman, footnote 80; Paper I]
- He proposed to prove the trapped surface conjecture first, as a local step toward WCC. [A: Li–Li–Zhu, p. 3] If family 390 is correct, this step is false in vacuum, and its use for WCC also fails, because a trapped surface does not give complete 𝓘⁺.

### 4.2 Regularity
- Shlapentokh-Rothman warns that the truth of WCC may depend on the functional framework, both for spacetimes and for the perturbations (pp. 390–391). [R] **So the general idea "change the topology" is taken.** I found no precise vacuum conjecture of this type.
- In the spherical scalar field: Christodoulou proved instability for perturbations of bounded variation; Zheng proved stability in a Hölder class (see LIT.md 3.1). [A]

### 4.3 An's result
- arXiv:2401.02003, Theorems 1.1 to 1.3. For the Einstein–scalar field system, outgoing perturbations of Christodoulou's naked singularity, which may be supported near one direction, form an apparent horizon that censors the singularity. The codimension is at least 2k for every k. [R]
- The theorems are local. They do not state complete null infinity. They do not conflict with family 390: other matter, and perturbations of low regularity. [I]

### 4.4 Li–Li–Zhu and related work
- arXiv:2609.23357: C^{1,α} gravitational perturbations of naked singularities of a perfect fluid give trapped surfaces. Again local. [A]

### 4.5 Vacuum naked singularities before December 2026
- Rodnianski–Shlapentokh-Rothman, arXiv:1912.08478, Theorem 1 (exterior), and Shlapentokh-Rothman, arXiv:2204.09891, Theorem 1.3 (interior). The metric is C^{1,s} in the null direction at the cone of the singularity. Null infinity is incomplete. [R]
- Their Remark 1.5 expects that a generic, sufficiently regular perturbation that does not vanish at the cone gives a trapped surface. [R] Family 390 contradicts this kind of expectation for *its own* solutions, not for theirs. [I]
- The survey lists two open questions, Section 4.5: stability or instability of these solutions, and naked singularities from smooth or C² data. [R] Family 390 and Zhang both claim the second.

### 4.6 Hoop conjecture, Penrose inequality, and final state
- See rows 11 to 13. Wald (p. 11) notes that even the "when" half needs WCC, because a trapped surface gives a black hole only under WCC. [R]

---

## 5. Threshold statements in vacuum

| statement | source | level | mark |
|---|---|---|---|
| fully visible collapse / black hole with visible singularity / hidden singularity, separated by B < C, on an open set of incoming radiation | Paper VI, Theorems A and 19.1; Lean `twoThresholds` | claimed proof | [R] |
| each strict phase is open; the two thresholds are zero sets of continuous functions on an open set of data | Paper VI, Corollary 19.2 | claimed proof | [R] |
| a dispersal phase next to either of them | not in the parts of Paper VI that I read; all five phases contain the same two singular ends | **no statement found** | [I] |
| vacuum threshold of black hole formation shows approximate discrete self-similarity, bifurcation, and instability of twist-free solutions | Pretorius, arXiv:2612.21206 (13 December 2026); also Baumgarte–Gundlach–Hilditch, arXiv:2606.27431 | numerical, axisymmetric | abstracts [A] |
| extremal Kerr as critical solution | Kehle–Unger, Conjecture 5 | conjecture | [R] |
| full description of the threshold near Reissner–Nordström | Angelopoulos–Kehle–Unger, arXiv:2603.10378 | theorem, spherical symmetry, Einstein–Maxwell–scalar field. The authors say that in 3+1 vacuum no part of their general conjecture is understood (p. 24) | [R] |

**So a theorem on dispersal versus visible singularity in vacuum is free.** A theorem on visible singularity versus hidden singularity is taken by Paper VI for its family.

---

## 6. Consequence for the campaign's candidates

Candidates from `CORRECTED_WCC_STATEMENTS.md` (Section 6) and `TRAPPED_COMPLETENESS.md`:

| candidate | prior work found | assessment |
|---|---|---|
| trapped surface ⟹ complete 𝓘⁺ | rows 4 and 5 | claimed false. Do not use |
| trapped surfaces are never visible, also if 𝓘⁺ is incomplete | Hawking–Ellis; Claudel; Paper VI for its class | mostly known. Novelty only in weaker hypotheses |
| all incompleteness meets the future of an outer trapped region ⟹ complete 𝓘⁺ | spherical analog: Dafermos's hypothesis that first singularities from non-trapped points occur only at the center. No vacuum version found | not found; cite Dafermos |
| black region plus a condition on the horizon (no end at finite advanced time, slow area growth) ⟹ 𝓘⁺ does not end | spherical: Dafermos, Theorem 2. Vacuum: Paper VI shows unbounded area with incomplete 𝓘⁺, and bounded area with complete 𝓘⁺, but states no implication in the parts read | not found as a theorem; the *correlation* is published in Paper VI and must be cited |
| generic data with complete 𝓘⁺ have bounded visible curvature | Paper VI gives both the failure at b = C and its exceptional character inside its family | not found as a general conjecture |
| density of complete 𝓘⁺ in a topology of low differentiability | general remark in Shlapentokh-Rothman 2025; spherical results of Christodoulou | precise vacuum statement not found |
| near Kerr or near Minkowski | Section 3 | proved by others |

---

## 7. Coverage and limits

- **arXiv.** API query by submission date, 29 December 2026 to 1 January 2027, for gr-qc (120 entries), math.AP (first 300), and math.DG (121), filtered by keywords in title and abstract. No response to the claim found. Further keyword queries covered September to December 2026. Papers written after 31 December would not be listed yet, because of announcement delay.
- **GitHub.** Repository and issue search through the unauthenticated API, and READMEs of the relevant hits.
- **Zenodo.** The API and the record pages refused access (403). Only a web search restricted to zenodo.org was possible. **Zenodo is therefore not covered properly.**
- **MathOverflow and Physics StackExchange.** No question about the claim. **Hacker News:** links and short comments, no technical objection.
- **Blogs.** Web searches for known relativists and mathematicians found nothing. X could not be opened.
- **Not opened in the original:** Christodoulou 1999 (paywall), Penrose 1999 (login required), Geroch–Horowitz 1979, Hawking–Ellis, and Christodoulou–Klainerman 1993. Statements from them are secondary.
- **Family 390.** I read the introductions of Papers I, V, and VI, and the statements named above. I did not check proofs.
- Downloads were kept in a temporary directory outside the repository and were deleted.

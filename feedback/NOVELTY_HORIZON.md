# Prior-work check for the horizon statements (A) to (D) (2027-01-01)

**Link to WCC/SCC:** statements (A) to (D) are the campaign's candidate true forms of weak cosmic censorship (WCC) after the claimed vacuum counterexample of openai/math, family 390. This file decides which of them are already in the literature. It has no consequence for strong cosmic censorship (SCC).

**Result:** (A) and (B) were not found. (C) is known. (D) follows easily from known results.
- **(A) appears new** as a statement without symmetry. The spherical analog is Dafermos, gr-qc/0403032, Theorem 2. Family 390 computes examples that agree with (A), but the parts read state no implication of this kind.
- **(B) appears new** as a statement. Its technique is standard, and its hypothesis is strong. In spherical symmetry it is immediate from global hyperbolicity.
- **(C) is known.** Landsman, arXiv:2205.01680, Theorem 8, states it for globally hyperbolic spacetimes, with a sketched proof. For strictly trapped surfaces a full proof follows in a few lines from Chruściel–Delay–Galloway–Howard, gr-qc/0001003, Proposition 4.10 and Remark 4.5.
- **(D) follows easily from known results.** The part on singular ends follows from Galloway–Woolgar, gr-qc/9609007, Lemmas 4 and 5, plus global hyperbolicity. The curvature bound is compactness of causal diamonds plus a bound near infinity.

**Implication:** only (A) and (B) can be offered as possible new theorems. (C) and (D) must be presented as known or elementary, with these citations. The text on Lemma 2.1 and Theorem 2.3 in EXTERIOR_CENSORSHIP.md needs the two additional citations for (C).

**Verdict: good** for (A) and (B). **Bad** for (C) and (D) as novelty claims. Their truth is not affected.

"Appears new" means "not found in the coverage of Section 6". It is not a proof of novelty. Hawking–Ellis, Wald, Geroch–Horowitz, Christodoulou 1999, and the papers of Królak and Newman from 1983 to 1993 could not be opened in full text.

Marks: **[R]** read in source (the statement; the proof only where I say so). **[A]** abstract or secondary source. **[I]** my inference. WASE = weakly asymptotically simple and empty. 𝓘⁺ = future null infinity. M̄ = M ∪ 𝓘⁺. Theorem numbers of family 390 are computed from the source counters.

---

## 1. Statement (A)

**Statement.** Regular far region, nonempty black region F, H = ∂F. (H1): H∩{y ≥ a} is compact for every a > 0. (H2): liminf a²·Area(H∩{y = a}) = 0. Then the retarded time u is unbounded on the far region. (TRAPPED_COMPLETENESS.md, Theorem 3.1.)

| nearest prior result | source and number | what is the same | what differs | judgment | mark |
|---|---|---|---|---|---|
| A nonempty black region implies complete 𝓘⁺ | Dafermos, gr-qc/0403032, Theorem 2; proof in Sections 5.1 to 5.4 | Same logical form. The proof uses that the horizon "cannot terminate before reaching i⁺" and that r ≤ 2M_f on the horizon (Lemma 3). These are the analogs of (H1) and (H2) | Spherical symmetry, null energy condition, and the extension principle ΣT′. There (H1) is *derived* from ΣT′, and the bound on r is *derived* from monotonicity of the mass. In (A) both are hypotheses. His conclusion is stronger: 𝓘⁺ is complete | known only in spherical symmetry | [R], proof read |
| A (marginally) trapped surface implies complete 𝓘⁺ | Kommemi, arXiv:1107.0949, Corollary 1.2, credited to Dafermos | same | spherical Einstein–Maxwell–Klein–Gordon system | as above | [R] |
| For a finite last cut with a regular tie, the horizon has the area law y·Area → J > 0 and the late section areas tend to ∞. For a complete 𝓘⁺ the limit area is the final Kerr area | Family 390, Paper VI, Propositions 19.29 to 19.31, Theorem 19.34 | The same correlation: when 𝓘⁺ ends in all directions and a horizon exists, its sections at small y are not compact. The converse fails: at b = C one generator is missing and 𝓘⁺ is complete | Statements on one constructed family, proved by its optical geometry. No general implication is stated. Since y²·Area → 0, condition (H2) holds there, and (H1) is the condition that fails | does not contain (A); must be cited as the example | [R]; the last sentence [I] |
| The same for data changed inside a black ball | Paper VI, Theorem 21.3 (preservation of the visible future) and Theorem 21.8 | the horizon and the last cut are unchanged, and the areas are unbounded | no implication from the horizon to 𝓘⁺ | does not contain (A) | [R] |
| Predictability fails on the horizon when the spacetime is future asymptotically predictable but not strongly so: some horizon generators are then incomplete | Rudnicki–Budzyński–Kondracki, gr-qc/0606007, p. 4, remark that refers to Hawking–Ellis | It names the condition "no singularity on the event horizon", which is close to (H1) and to Proposition 3.3 | The remark assumes the WASE class and energy conditions. 𝓘⁺ is given in advance, and nothing is concluded on its length | partial; cite it for the meaning of (H1) | [R] |
| Singularities on the event horizon under generic perturbation | Tipler 1977, Phys. Rev. D 16, 3359 | same object | instability statement for extended solutions | not (A) | [A] |
| Horizons cannot pinch off in finite affine parameter | Horowitz–Maeda, hep-th/0105111, theorem in Section 2 | Works in the maximal development and defines the horizon from the part of 𝓘⁺ that exists, without assuming censorship | The conclusion is on lengths of curves on the horizon. It uses an energy condition. It does not conclude anything on 𝓘⁺ | not (A) | [R] |
| Limit structure of the upper end of 𝓘⁺ determines the late horizon topology | Tomizawa–Siino, gr-qc/0209043; gr-qc/0505072 | Relates the last part of 𝓘⁺ to the horizon | Index theorem for black hole coalescence. The direction is from 𝓘⁺ to the horizon | not (A) | gr-qc/0209043 read in part; the other [A] |
| A black region built from singularities, without 𝓘⁺ | Wheeler, arXiv:2205.12942, Theorems 1 and 2, Conjecture 3 | relates singularities, black regions, and WCC | other definition of the black region; no statement on 𝓘⁺ | not (A) | [R] |
| No relation between a trapped surface and complete 𝓘⁺ is known beyond spherical symmetry | Li–Liu, arXiv:1710.02422, p. 4 | confirms that the question was open in 2017 | no theorem | supports novelty | [R] |
| Incompleteness of M does not give information on completeness of 𝓘⁺ | Dafermos–Luk, arXiv:1710.01722, footnote 6 | same point, for data near Schwarzschild | no theorem | supports novelty | [R] |
| Definition and survey of WCC in vacuum | Shlapentokh-Rothman, C. R. Mécanique 353 (2025), Definition 1.2, Conjecture 5 | the notion of complete 𝓘⁺ | The numbered statements that I listed contain no horizon criterion | supports novelty | [R] for these items |

**Judgment: appears new.** No source gives an implication from horizon conditions to the length of 𝓘⁺ without symmetry. Limits:
1. **The structure of the proof is Dafermos's, without symmetry.** The campaign report says this already. Any public text must say it too.
2. **The tools are standard.** They are an open-and-closed argument along a congruence, limit curves, and a projection to the sphere. An expert may call the result elementary. The content is the choice of the hypotheses. [I]
3. **The conclusion is weaker than completeness.** It excludes only a uniform bound on retarded time. A short form such as "𝓘⁺ is complete" would be false.

---

## 2. Statement (B)

**Statement.** Let (H1) hold. Let c be large, and let no focal or crossing point of the incoming cone C_c lie on H∩{ρ = c}. Then each generator of C_c enters F, and {ρ ≤ c}∖int F in J⁺(Σ) is compact. (TRAPPED_COMPLETENESS.md, Theorem 3.4.)

| nearest prior result | source and number | what is the same | what differs | judgment | mark |
|---|---|---|---|---|---|
| The rectangle between the horizon and 𝓘⁺ lies in the development | Dafermos, gr-qc/0403032, proof of Lemma 3 (the set X is open and closed) | regularity moves from the horizon into the exterior by an open-and-closed argument | Spherical symmetry and ΣT′. The argument is part of a contradiction and uses bounds on r and on the mass | analog | [R] |
| The spherical case of (B) | no source needed | In the quotient, a horizon point q with advanced time c has all of {v ≤ c} outside the black region in its causal past. So that region lies in J⁻(q)∩J⁺(Σ), which is compact | no cone condition needed | immediate in symmetry. So (B) is the replacement of one causal diamond by a whole cone | [I] |
| The boundary of the future of a compact set is compact, by projection to the Cauchy surface | Penrose 1965; restated in Dafermos–Rodnianski, arXiv:0811.0354, Theorem 2.2, and Landsman, Theorem 1 | The same projection argument: an achronal compact hypersurface maps to an open and closed subset of Σ | The classical argument gives incompleteness. Here it gives a compact region | tool, not the statement | statements [R] |
| The region between an outgoing cone and the quasi-local horizon is globally hyperbolic and has a compact Cauchy surface with boundary | Chruściel, gr-qc/0201053, Theorem 7 and its proof | compactness up to the horizon at one time | The boundary at infinity is a timelike hypersurface T given in advance, and its horizon section is assumed to be a manifold. The aim is topology of the section | related, not (B) | [R], proof read |
| The exterior up to the horizon is foliated by surfaces S(τ) in a strongly future asymptotically predictable space | Hawking–Ellis, Proposition 9.2.3 | regularity of the exterior including the horizon | There it is a consequence of predictability, which is *assumed*. In (B) regularity is derived from conditions on the horizon | related, not (B) | [A], through gr-qc/0001003, Appendix B |
| Compactly generated Cauchy horizons have complete generators | Minguzzi, arXiv:1406.5909; arXiv:1406.5919, Theorem 1 | compactness conditions on a horizon | Cauchy horizons, and a conclusion on their own generators | not (B) | abstract and statement [R] |
| Retention and properness; compactness of causal paths | Paper VI, Propositions 19.25 and 19.26 | Compact diamonds, and a proper embedding of the exterior region | proved from the construction, not from a condition on the horizon | does not contain (B) | [R] |

**Judgment: appears new,** and less strong than (A).
1. The hypothesis on focal and crossing points restricts its use. It can fail for two black holes.
2. In symmetry it is trivial, as shown above. So only the version with a full cone has content.

---

## 3. Statement (C)

**Statement.** M globally hyperbolic, null energy condition, every generator of 𝓘⁺ starts at spatial infinity. Then no closed (weakly) trapped surface meets I⁻(𝓘⁺). No completeness of 𝓘⁺ and no predictability are assumed. (EXTERIOR_CENSORSHIP.md, Lemma 2.1 and Theorem 2.3.)

| nearest prior result | source and number | what is the same | what differs | judgment | mark |
|---|---|---|---|---|---|
| In a globally hyperbolic spacetime with null energy condition that is asymptotically flat at 𝓘⁺, each future trapped surface lies in M∖I⁻(𝓘⁺) | Landsman, arXiv:2205.01680, Theorem 8 | The same conclusion. The hypothesis is global hyperbolicity of M. No predictability, and no explicit completeness of 𝓘⁺ | The proof is a sketch. It does not treat the past ends of generators or the case of zero expansion. His definition (footnote 54) asks 𝓘± ≅ ℝ×S² | **states (C)** for trapped surfaces | [R], sketch read |
| If M is globally hyperbolic and 𝓘⁺ satisfies a regularity condition, then a compact set C that is visible sends a null geodesic in ∂I⁺(C) from C to 𝓘⁺ | Chruściel–Delay–Galloway–Howard, gr-qc/0001003, Proposition 4.10 with V = M; Corollary 4.14; Definition 4.3; Remark 4.5 | For null 𝓘⁺ the regularity condition says: some generator that meets I⁺(C) leaves it when followed to the past. This is a *weaker* form of the anchoring condition. The closure M̄ need not be causally simple (Remark 4.12). Completeness of 𝓘⁺ is not assumed | Stated for compact sets near the horizon, and used for the area theorem. The proof works for each compact C with the same property [I] | **implies (C) for strictly trapped surfaces:** the geodesic is complete and has no focal point, against Raychaudhuri's equation | [R], proof read; the last step [I] |
| No weakly trapped surface in D = I⁻(𝓘⁺) | Chruściel–Galloway–Solis, arXiv:0808.3233, Theorem 6.1 | weakly trapped surfaces; no completeness | D∪𝓘⁺ is assumed globally hyperbolic; J⁺(K) must not contain all of 𝓘⁺ | known with this hypothesis | [R] |
| The same for null, spacelike, or timelike 𝓘⁺ | Chruściel–Galloway, arXiv:1803.02339, Theorem 2.1, Example 2.3 | weakly trapped surfaces | J⁺(K, M̄) closed for compact K is a hypothesis | known with this hypothesis | [R], proof read |
| Trapped surfaces imply a nonempty quasi-local black region | Chruściel, gr-qc/0201053, remark after Theorem 8 | no 𝓘⁺ and no completeness | timelike boundary with a null convexity condition; twice differentiable trapped surfaces | parallel result | [R] |
| Revised Hawking–Ellis theorem | Claudel, gr-qc/0005031, Theorem 3.2 | invisibility | future asymptotic predictability and chronological consistency are assumed | known, stronger hypotheses | [R] |
| The original theorem | Hawking–Ellis, Proposition 9.2.1; Wald, Proposition 12.2.2 | invisibility | predictability is assumed. Two papers say that the proof of 9.2.1 has a gap about the past ends of generators | known, stronger hypotheses | [A], through gr-qc/0005031, gr-qc/0001003, and arXiv:2303.06788, Proposition A.1 |
| In the maximal development, trapped surfaces do not lie in the past of the existing part of 𝓘⁺ | Horowitz–Maeda, hep-th/0105111, Section 2 | the same claim for a possibly incomplete 𝓘⁺ | stated in the text without proof | shows that (C) was used as known in 2001 | [R] |
| "Every trap lies in the black region" | Paper VI, Lemma 19.27 | weakly trapped surfaces, with an incomplete 𝓘⁺ and low regularity | only for the class of the paper | known for that class | [R] |

**Judgment: known.** What may remain of Theorem 2.3:
- Lemma 2.1: the causal relation from compact sets is closed in M̄, derived from anchoring. I did not find this statement. By the second row it is **not needed** for strictly trapped surfaces.
- Weakly trapped surfaces under anchoring alone, and conformal metrics that are only C¹. These are technical extensions.

**Correction for EXTERIOR_CENSORSHIP.md, Section 2.5.** It says that "the causal hypothesis on the completion is automatic" is the new part. The second row shows that the 2000 paper already separates conditions on M from a condition on the past ends of 𝓘⁺. That sentence should be weakened.

---

## 4. Statement (D)

**Statement.** Let 𝓘⁺ be anchored. (D1) If 𝓘⁺ is complete, curvature visible before a finite Bondi time, in J⁺(Σ), is bounded. (D2) A singular end with compact trace is not seen at a finite Bondi time. (EXTERIOR_CENSORSHIP.md, Theorems 3.1 and 3.2.)

| nearest prior result | source and number | what is the same | what differs | judgment | mark |
|---|---|---|---|---|---|
| A curve that is visible from a point of 𝓘⁺ is also visible from points of M, if no compact set signals to arbitrarily small neighborhoods of i⁰ | Galloway–Woolgar, gr-qc/9609007, Definition 3, Lemmas 4 and 5 | The same hypothesis (i⁰ avoidance) and the same mechanism. "Weakly visible" is the limit condition used in (D2) | No Cauchy surface is assumed, so they do not draw the next conclusion | **gives (D2)**, see below | [R], proofs read |
| No naked singularity relative to N means: no inextendible curve c and x ∈ N with I⁻(c) ⊂ I⁻(x). For N = I⁻(𝓘⁺) this is equivalent to global hyperbolicity | Landsman, Definition 3 and Theorem 4; the choice N = 𝓘⁺ is credited to Geroch–Horowitz 1979 | (D2) is the case N = 𝓘⁺ | Landsman states that for other N at best a one-sided implication exists. He gives no anchoring condition | definition known; (D2) close | [R]; original [A] |
| In the maximal Cauchy development a naked singularity must be described by incompleteness of 𝓘⁺, and not by visibility | Dafermos–Rodnianski, arXiv:0811.0354, Section 2.6.2 | the interpretation of (D2) | explanation, no theorem | known as principle | [R] |
| If M̄ is globally hyperbolic as a manifold with boundary, J⁺(p)∩J⁻(q) is compact, also for q ∈ 𝓘⁺ | gr-qc/0001003, Section 4.1, definition | gives the compact sets that (D1) needs | global hyperbolicity of M̄ is assumed | (D1) follows | [R]; the last step [I] |
| First arrivals from a singular geodesic converge to the last cut, uniformly in angle | Paper II, Theorem 2.8; Paper VI, Proposition 19.28; also proved in Paper I | the same fact as (D2), with uniform convergence and more structure | Needs confinement hypotheses on the causal paths, or the constructed class. Theorem 3.2 replaces them by anchoring | known for a class | [R] |
| Limit-path compactness up to an incomplete 𝓘⁺ | Paper VI, Proposition 19.26 | the compactness behind (D1) | only for the class | known for a class | [R], proof read |
| If predictability fails, accessible naked singularities exist arbitrarily far in the future, outside the horizon | Newman 1984, Gen. Relativ. Gravit. 16, 175 | similar in form to "violations occur only at late times" | WASE setting with an extension beyond the Cauchy horizon. The theorem itself was not seen | **not settled**; the full text should be read | [A] |
| Censorship theorems for strong curvature singularities | Królak 1986, Class. Quantum Grav. 3, 267; Królak 1987, Phys. Rev. D 35, 2297; Królak–Rudnicki 1993, Int. J. Theor. Phys. 32, 137; Rudnicki et al., gr-qc/0203063, Theorem 1 | they exclude visible singularities | They assume a type of singularity or preceding trapped sets. They prove predictability. They do not treat the maximal development with its own 𝓘⁺ | not (D), not (A) | gr-qc/0203063 [R]; the others [A] |

**Derivation of (D2) from Galloway–Woolgar [I].** Let γ be a future inextendible curve with compact trace.
1. Suppose that γ(s_n) ∈ J⁻(q_n) and q_n → q ∈ 𝓘⁺, with s_n → the end. Then γ is weakly visible from a slightly later point of 𝓘⁺.
2. By Lemma 5 it is weakly visible from a point y ∈ M. By Lemma 4 it lies in I⁻(w) for each w ∈ I⁺(y).
3. So γ, to the future of Σ, lies in the compact set J⁻(w)∩J⁺(Σ). An inextendible causal curve leaves each compact set. This is a contradiction. ∎

*One care point.* Lemma 5 is printed for each inextendible causal curve. Its proof needs that γ does not itself end at 𝓘⁺. An escaping null ray is a counterexample to the printed wording. Anchoring and compact trace exclude this case.

**Derivation of (D1) [I].** Away from spatial infinity, J⁻(C)∩J⁺(Σ) is relatively compact in M̄. So curvature is bounded there if it is bounded near 𝓘⁺ and near spatial infinity. Both bounds are hypotheses of Theorem 3.1 (condition (B) in that file). Completeness of 𝓘⁺ enters only in the reading, and not in the proof.

**Judgment: follows easily from known results.** I did not find (D1) or (D2) as displayed theorems for the maximal development. They should be called lemmas.

---

## 5. Family 390: does any lemma state (A) or (B)?

**No, in the parts read.** [R]
- I listed all numbered statements of Paper VI, Sections 19 and 21. I read the text around Propositions 19.25 to 19.30, Lemma 19.27, Theorem 19.34, and Theorem 21.3.
- All statements on the horizon concern one family, with a gap parameter δ. The case δ > 0 means that the last cut is finite in all directions.
- **Agreement with (A).** For δ > 0 with a nonempty horizon, each horizon generator ends at the last cut (Proposition 19.29). The two limiting rays of each fan are deleted (Proposition 19.30). So the horizon section at small y is not compact, and (H1) fails. This is the exit that (A) predicts. [I]
- No sentence found there says that this failure is necessary in general.
- Papers I, II, and V: I searched for statements on the event horizon and the black region. Paper I has an empty black region. I found no general implication.
- The eight Lean statements listed in `lean/docs/390.md` contain none, by their descriptions.

**Recent AI-assisted preprints.** None states (A) or (B), judged by title or abstract. The nearest are:
- Zenodo 25536082 (22 December 2026): one exterior that is compatible with a complete interior or with any number of trapped spheres. It is consistent with the view that trapped surfaces carry no information on 𝓘⁺. [A]
- Zenodo 25239451 (15 December 2026): a finite radiation record does not determine null completeness. [A]
- Zenodo 25821021: a smooth vacuum example with incomplete 𝓘⁺. [A]

---

## 6. Coverage and limits

**Channels.**
- arXiv: 25 abstract or author queries through the API. Several returned nothing, because the abstract search is exact. No full-text search exists there.
- INSPIRE: title and author queries. Some failed with connection errors and were only partly repeated. Zero hits for some queries may be an artifact of the query form.
- OpenAlex: keyword queries over all years, and from 1 December 2026. This index includes Zenodo records, and so it repairs in part the earlier gap for Zenodo. Records of the last days may be missing.
- GitHub: repository and issue search without login, for items created after 20 December 2026. The search reported 42 repositories. The first 40 were screened by title and description.
- Web: about 12 queries.
- MathSciNet: not accessible. Nothing from it was used.

**Could not be opened in the original.**

| source | what was used instead |
|---|---|
| Hawking–Ellis, Chapter 9 | gr-qc/0005031; gr-qc/0001003, Appendix B; gr-qc/0201053 |
| Wald, Chapter 12 | arXiv:2303.06788, Proposition A.1 |
| Geroch–Horowitz 1979 | Landsman, pp. 14, 15, and 18 |
| Christodoulou 1999 | abstract, and the restatement of the 2025 survey |
| Penrose 1999 | abstract; the open-access copy refused the request |
| Hawking 1972 (Commun. Math. Phys. 25) | nothing |
| Królak 1986 and 1987; Newman 1986; Newman–Joshi 1988 | abstracts |
| Królak 1983; Królak–Rudnicki 1993; Newman 1983 and 1984 | search summaries of abstracts only |
| Joshi's books, including tables of contents | not seen. Only his reviews gr-qc/9702036 and arXiv:1311.0449, by keyword search. No theorem of type (A) to (D) was noticed |
| Sbierski | titles only. They concern inextendibility |
| Minguzzi, arXiv:1709.06494 | keyword search. It does not treat event horizons or 𝓘⁺ in the passages found |

**Highest remaining risk.**
1. Newman 1984 (both papers) and Królak 1983 to 1986 treat predictability and horizons by causal methods. One of them may contain a lemma near (B) or (D). A library copy should be read before any public novelty claim.
2. Hawking–Ellis, Section 9.2, may contain remarks that are close to Proposition 3.3.
3. I compared statements. I did not repeat the review of the proofs of (A) and (B).

**Recommended wording.** "We are not aware of a previous statement without symmetry. In spherical symmetry see Dafermos (2005), Theorem 2." This applies to (A) and (B) only.

**Files.** This report is the only file written. All downloads were kept in a temporary directory outside the repository and were deleted. Nothing downloaded was run.

# Prior-work search for the three targets (2026-12-27)

## 0. How to read this file

- [R] = I opened the source and read the cited statement. [A] = abstract, README, or listing only. [S] = search summary only, source not opened.
- DUPLICATE = same statement. PARTIAL = overlap, the rest is stated. ADJACENT = different statement.
- No verdict here says that a cited proof is correct.

## 1. Summary

| Target | Verdict | Strongest hit |
|---|---|---|
| 1. Kerr, all s > 1, generic Cauchy data | No duplicate found. Two PARTIAL hits from the last 5 days. | Zenodo 25620798, Theorem 1.5 |
| 2. k-self-similar solutions, k^2 not small | No duplicate found. The authors state the question as open. | arXiv:2605.16235; arXiv:2402.00062 |
| 3a. Relativistic Larson-Penston (LP), numerical radial mode count | DUPLICATE since 2001 | gr-qc/0101064, Table IV |
| 3b. Relativistic LP, rigorous mode count or nonlinear radial stability | No posted proof found. The original team probably works on it, and one talk abstract can be read as an announcement. | Schrecker, Oxford, 2026-11-23 |

## 2. Target 1: Kerr, all s > 1

### 2.1 Verdict

I found no statement with an exponent s < 2 for generic Cauchy data near Kerr. The conclusion "no p > 1" now exists for a different class of rotating vacuum interiors. The authors of that paper name the exact gap that target 1 fills.

### 2.2 Hits

| Hit | Class | Deciding text | What remains |
|---|---|---|---|
| Iarochkin, Mamleev, Solganik, Yurov, "The exact local strength of weak null singularities inside rotating vacuum black holes", https://zenodo.org/records/25620798, manuscript 2026-12-22, record 2026-12-25 [R: abstract, Sections 1 and 8] | PARTIAL | Theorem 1.5: "no extension of M_0 with metric in C^0 with W^{1,p}_loc, p > 1, has an endpoint on the open Cauchy horizon." Scope: "None of the results is a form of strong cosmic censorship for generic data." On family 264: "it does not treat 1 < p < 2". | Generic Cauchy data. The result assumes the Luk-Sbierski characteristic hypotheses and estimates (F1)-(F6). |
| truth-mines PR 1624 (Lean), https://github.com/tomato414941/truth-mines/pull/1624 [R: description] | PARTIAL | "component-confined conditional five-mode extraction criterion ... in C^0 with W^{1,s}_loc (1 < s <= infinity)" | Conditional on a curvature tail and on component confinement. No Kerr evolution. |
| truth-mines PR 1365 (Lean, 2026-12-24) [R: description] | PARTIAL | One-sided Cauchy-horizon obstruction for "every 1 < s < infinity" from curvature blow-up | Conditional. The global part has planar screens. |
| truth-mines issues/PRs 1699, 1714, 1762 (2026-12-26) [R: descriptions] | PARTIAL (tools, s = 2) | 1699: "does not establish the input on a generic vacuum development or settle strong cosmic censorship". 1714 proves a whole-patch energy bound at exponent 2. | Exponent 2, not general s. No genericity. |
| Li Yangcheng, Zenodo 25110872 = hexagon:2612.01346 (2026-12-12) | PARTIAL | Recorded in LIT.md 4.1. Other papers quote it as "the Kerr interior is not covered". | Kerr Cauchy data |
| Li Yangcheng, Zenodo 25243096 = hexagon:2612.02652 (2026-12-15) [A] | ADJACENT | Rosen plane waves, all exponents 1 <= p <= infinity | Not Kerr |
| Li Yangcheng, Zenodo 25084916 = hexagon:2612.01235 | ADJACENT | Spherical Einstein-Maxwell-scalar | Not vacuum |
| Cameron-Sbierski, arXiv:2609.05167 [A, bibliography R] | ADJACENT | Spherically symmetric extensions, L^s connection, s > 1 | Kerr without symmetry |
| Sbierski, arXiv:2409.18838 [R: one passage] | Expectation only | "we would expect that the weak null singularities in the interior of dynamical black holes are even inextendible in C^0 with W^{1,p}_loc for p > 1" | A proof |
| Iarochkin et al., Zenodo 25630230 (2026-12-25) [A] | ADJACENT | Size of the set of data that extend through Taub-type horizons. It cites family 264. | Not Kerr |
| Gunara, arXiv:2610.35012 [A] | ADJACENT | C^0-inextendibility of "full Kerr realizations" at the ring | Exact Kerr, not perturbations |

### 2.3 General-s averaged holonomy lemma

1. GitHub code search for "averaged holonomy" found the family 264 source and unrelated gauge theory only. I found no general-exponent version.
2. The searched lines of the family 264 source contain no W^{1,p} statement for p < 2, except a citation of the spherically symmetric result.
3. Three competing methods reach s > 1 by other means: the screen-current method of Li, its adaptation by Iarochkin et al., and the Lean versions in truth-mines. The lemma stays useful, but a paper must compare itself with all three.

### 2.4 Follow-ups of family 264

1. The openai/math repository was updated on 2026-12-27. The December additions concern number theory and transcendence. Family 264 still has three papers, and the main paper has no commit after the first one (2026-10-06).
2. OpenAlex lists two citing works: Zenodo 25620798 and 25630230.
3. postcutoff.com (checked 2026-12-25) reports no verdict and no error. Oh's essay [R: relevant pages] states "I have started organizing a reading group". I found no public notes or errata from it.

### 2.5 A competing route

Iarochkin et al., Question 8.1, asks if regular vacuum Cauchy data give event horizons with an upper tail bound. A positive answer, together with the Luk-Sbierski lower-tail hypotheses, would give p > 1 results by the tail route. Dafermos-Luk part II is "in preparation (2026)" in two bibliographies.

## 3. Target 2: k-self-similar naked singularities, k^2 not small

### 3.1 Verdict

No duplicate found. I found no numerical scan, no computer-assisted count, and no nonlinear result for non-small k.

### 3.2 Hits

| Hit | Class | Deciding text | What remains |
|---|---|---|---|
| Zheng, arXiv:2605.16235 [R: introduction] | Base, states the gap | "It would be an interesting open problem to generalize the current nonlinear stability results to all 0 < k^2 < 1/3." | All of target 2 |
| Singh-Zheng, arXiv:2605.16095 [R: search of text] | Base | Lemma 5.34: "For k sufficiently small ..." The resonance exclusion uses small k. | Non-small k |
| Singh, arXiv:2402.00062 [R: outlook] | PARTIAL (heuristic) | "the assumption of small-k is only required in analyzing the locations of poles ... It is in principle possible that additional mode instabilities ... could arise for small, but finite, values of k." This concerns the scalar wave equation on the fixed background. | The scan and the full linearized system. Exterior Proposition 1.1 is stated for all k^2 in (0, 1/3). |
| Harada-Maeda, gr-qc/0311014 (2003) [R: criterion] | PARTIAL (kink mode only) | "solutions with a regular similarity horizon and 4 pi kappa^2 < 1/2 are stable against the kink mode" (collapse case) | Kink modes only. I infer k^2 = 4 pi kappa^2 because their value 1/3 is the flat Friedmann solution. Check this normalization. |
| Zheng, arXiv:2609.33168 | ADJACENT | Charged naked singularities; general stability is left "for future work" | |
| An-Wu 2607.07134, 2609.04723; Li-Li 2609.15107; An-Chen-Singh 2610.20468 [A] | ADJACENT | Non-spherical perturbations, or extension principles | |
| Singh's thesis repository, github.com/singh-jaydeep/dissertation-work [R: text search] | ADJACENT | Two Mathematica notebooks for identities. No spectral scan is visible in the file list. | |

### 3.3 Announcements

Zheng's Columbia abstract (2025-11-07) describes "a transition mechanism between the stability and instability regimes". The 2026 papers fulfil this item, and it concerns regularity, not k. His homepage lists a talk in Chicago in January 2027; I found no abstract. INSPIRE lists 6 and 7 citations of the base papers. None treats non-small k.

## 4. Target 3: relativistic Larson-Penston collapse

### 4.1 Verdict

1. **The numerical radial mode count is not new.** Harada-Maeda did it in 2001 at k = 0.001, 0.008, 0.01, and 0.03. The "first verifiable step" in LIT.md 7.2 is a reproduction, except for complex eigenvalues.
2. **The rigorous theorem has no public proof that I found.** The team that owns the Newtonian proof and the relativistic construction is the most probable author. One talk abstract suggests that they have it; a later one does not.

### 4.2 Conflicting evidence from the original team

1. Schrecker, Oxford PDE seminar, 2026-11-23, https://www.maths.ox.ac.uk/node/83206 [R]: "I will present the nonlinear stability of a particular family of these blow-up profiles, the (relativistic) Larson-Penston solution. This is based on joint works with Yan Guo, Mahir Hadzic, and Juhi Jang."
2. Hadzic, seminar GeomInequAndPDEs, 2026-12-07, researchseminars.org [R]: "I will then explain the proof of nonlinear radial stability of the (Newtonian) Larson-Penston solution".
3. Clark, "A Guide to the Critical Collapse of a Perfect Fluid", arXiv:2612.11898, 2026-12-07 [R]: "The corresponding stability problem for the relativistic GRLP solution remains an open problem."
4. My reading: item 1 is ambiguous. The parentheses can mean "Newtonian and relativistic". Items 2 and 3 are two weeks later and support "not finished or not public".

### 4.3 Hits

| Hit | Class | Deciding text | What remains |
|---|---|---|---|
| Harada-Maeda, gr-qc/0101064 (2001) [R: Section on modes] | DUPLICATE of the numerical part | "For the FF and GRLP, there exists no repulsive mode." The gauge mode (1-k)/(1+k) is there too. "lambda in R is assumed". | Complex eigenvalues, error bounds, a proof |
| Clark, arXiv:2612.11898 [R] | Status source | "The absence of smooth spherical growing modes for GRLP has only been verified numerically at selected small values of w, extending to w = 0.03" | |
| Mitsuda-Tomimatsu, gr-qc/0605064 (2006) [A] | PARTIAL | "some sufficient conditions for the absence of non-oscillatory unstable normal modes with purely imaginary omega" | Oscillatory modes, and a check of the conditions for this background |
| Harada, gr-qc/0109042 [via Clark] | PARTIAL (kink mode) | The relativistic LP solution becomes kink-unstable at w = 0.036 | |
| Guo-Hadzic-Jang-Schrecker, arXiv:2509.12435 [A; code at github.com/mrischrecker/Larson-Penston-Stability] | ADJACENT (Newtonian) | Radial nonlinear stability for eps = 0 | eps > 0 |
| Maeda, Zenodo 24445536 [R: abstract, related work] | ADJACENT | Hunter-type background with small eps. The author separates it from the LP type. | LP type |
| Maeda, Zenodo 24466020 [A] | ADJACENT | Newtonian LP, one growing l = 2 mode | |
| Li-Li-Zhu, arXiv:2609.23357 [R: introduction] | ADJACENT | Non-spherical instability; spherical case "is not known" | |
| Cicortas-Rodnianski-Sandine, arXiv:2611.07762 [A] | ADJACENT, a warning | "all known regular self-similar implosion solutions of the isentropic compressible Euler equations are unstable to shock formation", with perturbations at the regularity threshold | No gravity. The function class of a stability theorem matters. |
| facebookresearch/atlas-lean PR 42684 [R: description] | NOT RELEVANT | States an LP collapse theorem as a wanted Lean statement; no proof | |

## 5. Query log

| Channel | Queries | Result |
|---|---|---|
| arXiv API, 2026-09-01 to 2026-12-28 | 30 keyword queries on abstracts: inextendible 10, Cauchy horizon 32, naked singularity 23, cosmic censorship 20, weak null singularity 2, Kerr interior 1, black hole interior 35, mass inflation 10, self-similar with Einstein 19 / collapse 37 / relativistic 10, gravitational collapse 55, holonomy with Lorentzian 8, low regularity 1, Einstein-Euler 16, critical collapse 12, Choptuik 3, locally square integrable 7, blueshift 2, trapped surface 27, isothermal 7, Euler-Poisson 28, Guderley 1, Penston 0. Wildcard and "continued collapse" queries: 0. | 300 papers; I read 170 filtered titles |
| arXiv by author, since April | Schrecker, Hadzic, Jang, Guo, Singh, Zheng, Sbierski, Gurriaran, Luk, Van de Moortel, Dafermos, Shlapentokh-Rothman, Cicortas, Hintz | No target hit |
| INSPIRE refersto | 2605.16095: 6. 2605.16235: 7. 2112.10826: 18. 2609.05167: 0. 2604.04877: 7. 2603.17911: 12. 2609.23357: 2. 2605.19143: 6. 2508.07655: 11. 2610.20469: 3. 1912.08478: 16. 2204.09891: 13. 2509.12435: no record | Titles read |
| OpenAlex cited-by | LP stability 14, GHJ 44, family 264 paper 2, Zheng 9 | Titles read |
| Zenodo API | 52 queries, each sorted by newest and best match, no final failure; examples: cosmic censorship 148, strong 28, weak 13, naked singularity 51, naked singularities 42, weak null singularities 4, mass inflation 91, critical collapse 81, Evans-Coleman 2, Guo-Hadzic-Jang 0, Singh-Zheng 0. Authors: Li Yangcheng 85 records, Iarochkin 67, Maeda 60, Perreault 142. | 1001 records; I read filtered titles. At most 25 records per query and sort order. |
| Hexagon Math API (new venue) | 24 terms: Kerr 24, censorship 10, Cauchy horizon 4, inextendib 7, weak null 4, naked 1, Penston 0, Einstein-Euler 0, Einstein 83, vacuum 118 | No target hit. The "collapse" query failed. |
| OpenAlex, DataCite, Crossref, HAL | 11 phrases since 2026-08-01 | No target hit |
| GitHub | 20 repository, 13 issue, and about 12 code queries; more inside truth-mines, physics-commons, unsolved-science, open-math-agents, formal-conjectures, openai/math | Section 2 hits |
| Palomar registry, Left to Solve | 7 and 8 terms | No target hit. Left to Solve lists general strong censorship; at least 16 people tried it, no accepted proof is shown. |
| Seminars | researchseminars.org API (8 terms, 7 speakers), Oxford, Columbia, Berkeley, IHES, Princeton, Bath | Section 4.2 hits |
| Homepages | Oh, Luk, Sbierski, Dafermos, Zheng | No target hit |
| Trackers and labs | Mathocalypse data.js, AI Proved What, postcutoff.com, Papex, Epoch, anthropics/formal-math | No target hit |
| Other languages | Chinese, Japanese, and French web searches; Zenodo in Chinese | No target hit |
| Web search | About 20 queries | Oxford talk found here |

## 6. Channels that failed, were blocked, or were only partly checked

1. Google Scholar and NASA ADS: redirect only; not usable. Semantic Scholar: rate limit on several papers; INSPIRE and OpenAlex covered most of them.
2. viXra and ai.viXra: HTTP 406 for direct access. One web search found nothing.
3. MathOverflow and Physics StackExchange: zero results for all six phrases since 2026-08-01. A control query worked for Physics only.
4. aiXiv: no working search. AIRR: empty page. IsItSolved: one text match attempt. QIQCOP and ProofAtlas: site not found at the guessed address. Valency Hub: I searched its DOI prefix through DataCite, not the site.
5. BIRS, Imperial, and Hintz's page: no access. Pages for Van de Moortel, Gurriaran, Jang, Singh, Hadzic, and Kehle: no usable content at the addresses I tried.
6. Fields Institute conference on singularities and cosmic censorship (May 2026): abstracts not found. Oberwolfach: no 2026 relativity report found.
7. Not searched: SSRN and Preprints.org sites (only through Crossref), ResearchGate, CNKI, Bilibili, LessWrong, grant databases, and full thesis listings. The Hugging Face search was weak.
8. arXiv: I used keyword queries, not a full listing. The newest filtered paper is from 2026-12-23. I read most items by title only.

## 7. Limits of this search

1. A search cannot show unposted proofs, private drafts, or private AI runs. "Not found" is not "open".
2. The AI-assisted groups move in days. Li and the Iarochkin group each posted more than 60 records on Zenodo. A search from today has a short life. Repeat Zenodo, Hexagon, and truth-mines before each major step.

### 7.1 Who most plausibly works on each target now (my judgment)

1. Target 1: Iarochkin, Mamleev, Solganik, and Yurov (they name the 1 < p < 2 gap); Li Yangcheng; the truth-mines operators; Luk, Sbierski, Dafermos, Oh, and Gurriaran on the tail route; OpenAI. Risk of an independent result soon: high.
2. Target 2: Zheng and Singh. Risk: medium. They state the problem and they own the method. The computer-assisted collapse authors (Goncalves, Matuzas, Hernanz) have the numerical tools.
3. Target 3: Guo, Hadzic, Jang, and Schrecker. Risk: very high. Maeda has the nearest relativistic mode-count tools. Risk: medium.

### 7.2 Consequences for LIT.md

1. Section 7.2 must cite gr-qc/0101064 as an existing numerical mode count, and the Oxford abstract as a possible announcement.
2. Section 7.1 must cite Zenodo 25620798 and truth-mines, and must state the difference: generic Cauchy data.

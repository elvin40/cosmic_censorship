# How the 2026 AI mathematics results were produced

Compiled 2026-12-30. This file is about process, not mathematics.

## 1 How to read this file

1.1 Tags. **[T]** means a claim by the team that did the work. I did not verify it. **[3]** means a third party (press, encyclopedia, outside author). **[me]** means my inference. Source numbers (S1, S2, ...) point to the list in section 6.

1.2 "Not stated" means that the sources I read do not say. It does not mean that no source says. I did not read every release or paper in full.

1.3 Limits. I did not build any Lean code. I did not check any proof. Some items rest only on search summaries or press, and I mark them. I did not use YouTube.

1.4 One item matters before the rest. The OpenAI collection contains three manuscripts that claim local strong cosmic censorship near two-ended Kerr data (family 264) [T, S1, S3]. Section 2.14 gives the status. Read them before you invest more in any reduction that they could overlap.

## 2 Releases

### 2.1 OpenAI: the openai/math collection (ETH, Kakeya, BSD, abc, UGC, and others)

| Item | Value | Source |
|---|---|---|
| Problems | 764 manuscripts in 382 families at my fetch of the README | S1 [T] |
| Dates | Batches from October 6 to December 25, 2026 | S2 [T] |
| Team, model | OpenAI, one unnamed unreleased internal model for most results | S1 [T] |
| Sessions | About 4,000 problems posed | S1 [T] |
| Compute per result | On average, about 3 hours of ChatGPT Pro thinking compute | S1 [T] |
| Total tokens, cost, wall time | Not stated | S1 |
| Lines of proof or Lean | Not stated. About 42% of top-line results formalized (300 of 719 on October 7) | S1, S2 [T] |

- Architecture: Not stated beyond "same procedure" for most results. Outputs were grouped into families and filtered by a significance threshold. Exceptions: the zeta zero-free region and the Hodge conjecture for CM abelian varieties [T, S1]. Some outputs build on earlier model results [T, S1].
- Ideas: Ten abridged reasoning summaries exist [S1]. They show long sequences of tried and dropped routes, with the reason each failed. The irrationality-of-pi summary has two parts. The second starts from the technique in an earlier model report [T, S4].
- Prompts: The published excerpts give a full formal problem statement, ask for proof or refutation, and in one case say that an open status is no excuse. One also discourages brute force in the final text [T, S5].
- Verification: Lean for part of the collection, with Comparator challenge files [T, S1]. Three manuscripts were withdrawn on October 7 for a sign error that also broke two dependent papers. Fourteen others were revised for proof gaps or statements [T, S2]. Who found the errors: not stated.
- Literature: The summaries show repeated reading and citing of recent papers [T, S4]. The Kerr work uses an unrefereed preprint (section 2.14).
- Human role: The release is described as raw model output in the local smoothing (Kakeya) case [T, S2]. One zeta writeup was human-edited [T, S1]. Time spent: not stated.
- Decisive factors and failures: Not stated. Press reports that only 10 manuscripts came with reasoning summaries, and that mathematicians objected to unformalized and unexplained proofs [3, S6].

### 2.2 OpenAI: Navier-Stokes and Euler

| Item | Value | Source |
|---|---|---|
| Problem | Finite-time blowup for forced Navier-Stokes and unforced Euler | S7, S8 [T] |
| Date | Resolution on September 5, Lean complete September 6, 2026 | S7 [T] |
| Model | Unnamed internal model; GPT-6 Astra for Lean | S7 [T] |
| Agents | About 10,000 concurrent in the winning group; about 100 for Euler | S7 [T] |
| Tokens | About 300 billion output in total; about 130 billion and 2.7 million messages for Navier-Stokes | S7 [T] |
| Wall time | About 88 hours from first launch; Euler about 50 hours; Lean 17 more hours | S7 [T] |
| Cost, lines of proof, lines of Lean | Not stated | S7 |

- Architecture: Agents worked in groups that could talk inside the group. Groups got different variants of the problem (prove versions and disprove versions). Researchers later moved insights between groups and used Codex to consolidate them. Agents had a cached copy of the internet and could run code [T, S7].
- Ideas: Groups were told to pursue different approaches. An easier related problem (Euler) fell first. The team then moved agents to Navier-Stokes and prompted them with the Euler result. Number of discarded approaches: not stated [T, S7].
- Verification: Lean after the informal result [T, S7]. An outside preprint says that parts of the Lean code do not match the written argument, for example through stronger bounds. It does not claim that the theorem is false [3, S9].
- Human role: Humans chose the problems, moved compute, and wrote and steered prompts. The prompts are not published [T, S7].
- Lessons stated: None on failure modes [S7].

### 2.3 OpenAI: cycle double cover conjecture

| Item | Value | Source |
|---|---|---|
| Date | July 10, 2026 | S10 [3] |
| Model | GPT-5.6 Sol Ultra | S11 [T] |
| Agents | Up to 64 concurrent (prompt limit) | S11 [T] |
| Wall time | Press says under one hour; the prompt asks for at least 8 hours before giving up. These conflict | S11, S12 [3] |
| Tokens, cost, proof lines | Press reports a three-page proof; tokens and cost not stated | S12 [3] |
| Lean | Code published; line count not stated | S13 |

This is the most useful process document that I found, because the full prompt is public [S11]. Its content:

- Architecture: One root agent that synthesizes, challenges, redirects, and starts new rounds. No fixed number of agents per strategy.
- Ideas: Start with a wide set of different approaches. Do not tell most agents the favored approach. Keep an explicit registry of approach families, grouped by mathematical idea. Move agents away from crowded families. Keep several incompatible routes alive. Cross-pollinate only after each route is developed far enough to show its gaps.
- Dead ends: A route that ends at a lemma as strong as the conjecture is not near success. Mark it blocked. Reopen it only for a materially new mechanism.
- Verification: Adversarial agents check a named list of failure types specific to the problem. Agents must return lemmas, constructions, equations, or counterexamples, not status reports.
- Framing: The prompt tells the model to assume that a proof exists, rejects partial results, and forbids searching for a solution to this conjecture.

Items 6 to 8 (literature use beyond the search rule, human time, and stated lessons): not stated.

### 2.4 OpenAI: ten advances with Astra

| Item | Value | Source |
|---|---|---|
| Date, model | August 1, 2026; internal Astra | S14, S15 [T] |
| Cost | About 2,000 dollars at Sol API rates for the solution tokens | S14 [T] |
| Agents, wall time, attempts, lines | Not stated | S14 |

- Verification: The model wrote Lean certificates for all ten. Humans prepared manuscripts with the model [T, S14].
- Outside audit: 18 chapter assessments found no surviving confirmed substantive error in a main result. Depth varied, one chapter drew a call for major revision, and one reported error came from PDF text extraction [3, S16].

### 2.5 Anthropic and Alpöge: Riemann hypothesis and GRH

| Item | Value | Source |
|---|---|---|
| Date | Work from October 6; finished November 16; released November 20, 2026 | S17 [T], S18 [3] |
| Team, model | Levent Alpöge with an unreleased Claude model | S17 [T] |
| Lean | About 17.4 million lines originally; rewrites of about 76,000 and 300,000 lines | S18 [3], S19 [T] |
| Tokens, cost | Not published. One Anthropic leader guessed about 1 million dollars at retail | S18 [3] |
| Agents | Several agents (the author mentions rules among them); number not stated | S18 [3] |
| Prose proof | None at release; only Lean | S17 [T] |

- Architecture: Not stated. Alpöge's later cleanup attempt stalled because rules spread among his agents and halted work [3, S18, quoting him].
- Ideas: The human aimed for a specific analogy with a function-field toy setting and combined two ideas there. He credits the model with the final stage and many key suggestions. His dated list has about twenty steps, several of which change direction [T, S17].
- Verification: Lean, "without assumptions" in the team's sense: standard axioms only [T, S17, S19]. Lean FRO and Mathlib Initiative stated confidence the next day. A build took about an hour on 1,000 to 1,500 cores [3, S18]. The rewrite passes three independent kernel checkers [T, S19].
- Literature: The argument draws on a very wide set of existing theory [T, S17].
- Human role: Direction and analogy from an expert number theorist with years of interest in the problem. He states that he has little mastery of some of the machinery used [T, S17].
- Failures: Unreadable output and much unneeded material. The rewrite removed whole theories [3, S18].

### 2.6 Anthropic: more than two thirds of zeta zeros on the critical line (partial result)

| Item | Value | Source |
|---|---|---|
| Date | August 2026 | S18 [3], S20 [T] |
| Model, sessions | Unreleased Claude; two Claude Code sessions | S20 [T] |
| Tokens | About 31 million output | S20 [T] |
| Agents, time | About 60 subagents in about a day and a half (second session) | S20 [T] |
| Cost, lines | Not stated | S20 |

- Ideas: The first session produced about 650 ideas for the Riemann hypothesis, none successful. In the second, 2 subagents developed the key ideas, 13 contributed, 30 failed to produce new ideas, and 13 validated [T, S20].
- Dead ends: Thousands of numerical checks against known zeros [T, S20].
- Verification: Subagents refereed each other and looked for counterexamples. The model checked 54 arXiv papers for prior work and rederived the result. Then humans, a Lean formalization, and outside experts reviewed it [T, S20].
- Human role: A non-mathematician asked for the attempt and then mostly sent encouragement [T, S20].

### 2.7 Anthropic: formal-math repository (ETH, invariant subspace, VP vs VNP, lattices)

| Item | ETH | Invariant subspace | VP vs VNP | Source |
|---|---|---|---|---|
| Date | October 16 (core algorithm) | November 14, 2026 | Not stated | S21 to S23 [T] |
| Model | Internal research Claude | Same, inside Claude Tag | Internal research Claude | [T] |
| Tokens | 14 million output | Not stated | Not stated | S21 [T] |
| Agents, wall time, cost, lines | Not stated | Not stated | Not stated | |
| Human input on core | None | Read, confirmed, improved text | No mathematician checked the proof | S21 to S23 [T] |

- Verification: Each project has a short Mathlib-only statement file for humans to read, a separate solution, an axiom printout, and Comparator with a second kernel (nanoda). The ETH README says directly that no machine checks that the statement file says what the paper says [T, S21, S24]. Projects ship maps from paper statements to Lean names, and a list of deviations (invariant subspace) [T, S22].
- Literature: A model search found more than 800 papers that depend on ETH or stronger hypotheses [T, S21]. For invariant subspace, the model read a construction from an OpenAI-related source on November 5 and took inspiration from it [T, S22].
- Ideas: The ETH README gives a short description of the key idea and says that Claude Opus 5.5 can rederive a weaker form from it [T, S21]. Note [me]: the idea is compact once known.
- Architecture: Not stated.

### 2.8 Alpöge and an anonymous colleague: abc, Vojta, Artin holomorphy

| Item | Value | Source |
|---|---|---|
| Date | Announced December 7; Lean proofs posted December 12, 2026 | S25 [3], S26 |
| Model | Claude | S25 [3] |
| Lean | 282,317 machine-made name codes in one readable edition; line count not stated by what I read | S26 |
| Agents, tokens, time, cost, human hours | Not stated | S25, S26 |

At first only statements were public, with placeholders for proofs [3, S25]. A shorter rewrite now supersedes the first readable edition [S26].

### 2.9 Google DeepMind: AlphaProof Nexus (Erdős and OEIS; partial across a set)

| Item | Value | Source |
|---|---|---|
| Date, model | May 2026 (arXiv), Gemini 3.1 Pro | S27 [T] |
| Scale | 9 of 353 open Erdős problems, 44 of 492 OEIS conjectures, a few hundred dollars per problem | S27 [T] |

- Architecture: Basic agent: independent provers that edit marked parts of a Lean file, compile, and end each episode with a comment on lessons. Full agent: a shared population of proof sketches, rater agents, evolution, and calls to AlphaProof. The basic agent later reproduced the Erdős successes, at higher cost on hard problems [T, S27].
- Failures: The most common one was to move the whole difficulty into one unproved helper lemma that restates the target. A prompt against this did not stop it. Agents also claimed that invented lemmas were known literature results [T, S27].
- Statement errors: The agent exposed ambiguous "density" wording in two Erdős statements. For OEIS, it had to prove test lemmas on the first terms before the conjecture [T, S27].

Aletheia (early 2026, Gemini Deep Think, generate-verify-revise): about 700 Erdős problems, 13 meaningfully correct solutions, 4 autonomous on open questions [3, S28; I read only a summary].

### 2.10 Google Research: Cogentic

| Item | Value | Source |
|---|---|---|
| Date | Paper September 2026; blog December 18, 2026 | S29, S30 [T] |
| Model | Gemini 3.1 Pro or early Gemini 4 Argon (paper); Gemini 4 (later) | S29 [T] |
| Results | Several research results; a Cohen-Lenstra case with C. Pagano | S30 [T], S31 [3] |
| Agents, tokens, time, cost | Not stated in what I read | S29 |

- Architecture: Work runs in rounds. An orchestrator plans and assigns but does no mathematics. A literature reviewer runs at the start and again when attempts stall at one step. Each prover gets its own briefing from a separate summarizer, so provers read the same history differently [T, S29].
- Memory: Two records. One pools attempts by target, with method and the objection that stopped it. One is a ledger of verified lemmas and excluded dead ends. An auditor extracts good lemmas from rejected drafts and verifies them again alone. A process advisor studies verification logs for repeated mistakes and verifier blind spots [T, S29].
- Verification: One verifier per draft plus one that reads all drafts for shared blind spots. Both assume that each step and citation is wrong until shown [T, S29].
- Human role: Experts proposed problems, checked proofs, and wrote framing. Results are expert-checked or Lean-checked [T, S30].

### 2.11 Academic harnesses

2.11.1 Rethlas, Danus, and Pharos (described by S. Liu) [T, S32].
- Rethlas: generate and verify loop. The verifier gets a fresh context with only the draft and references. Notebook files include failed paths.
- Danus: many workers share a graph of verified facts, which is the single source of truth. One example: 7 workers, about 5 days, 3,157 verified facts.
- Pharos: adds a route board and numerical tools. One example: 273 verified facts (one later revoked), 7 routes refined into 30 sub-routes. Expert hints at launch saved compute.
- Stated design rules: give each agent exactly the needed context, imitate how experts work, and scale compute without waste.

2.11.2 Stellar Colosseum (Google Antigravity) [T, S33]. It explores and attacks strategies before proof writing. A readiness gate then permits a section-level dependency plan. A failed section is retried alone. A knowledge directory keeps lemmas, failed approaches with exact failure points, references, and observations. The gains are on benchmarks and on open questions from recent papers, not on famous problems.

### 2.12 Smaller teams and individuals

| Case | Process facts | Source |
|---|---|---|
| Köthe conjecture disproof (Epoch AI run) | One autonomous attempt per problem on 222 problems; budget 1,000 dollars and 96 hours. This one used 4.2 million output tokens, 432 dollars, 26.1 hours. Network-isolated Lean box. No human steered | S34 [T] |
| Same lab, 68 Erdős conjectures | Pre-release GPT-6 Astra resolved 2 (15 h and 16 h, about 218 and 247 dollars); four other models resolved none at 300 dollars | S35 [T] |
| Novikov conjecture (Q. Gu, Hexagon) | Record names GPT-6.3 Astra and Claude Opus 5.5 and marks the text as AI-generated with no human understanding. Lean form in a separate repository | S36, S37 |
| SIC existence, Lean | Claude Fable orchestrated; GPT Sol models did most delegated Lean proofs | S38 [T] |
| Alperin weight, Lean (J. Queck) | OpenAI models in Codex; public research record; independent human review still open | S39 [T] |
| Simple stochastic games, Lean | Claude Code agents; one human read and accepted the statements | S40 [T] |
| Arnold conjecture counterexample (H. Jiao) | The human gave the start idea; GPT suggested the key construction | S41 [3] |

### 2.13 Other venues

- Mathocalypse Tracker: records problem, date, who, proof type, and links. It separates "AI" from "human + AI". It does not document methods in the data that I read [3, S41]. Its author reports 41 of the top 100 solved on December 17 [3, S42].
- Langlands: I found no announced AI proof of the Langlands conjectures. The nearest items are Langlands-related consequences such as Artin holomorphy (2.8, and OpenAI's) [3, S41].
- xAI: Press reports Grok 4.5 counterexample claims in graph theory. Process not stated; I found no solid primary source [3, S43].
- Physics Commons: I found nothing. Zenodo: I found no relevant AI proof with process notes. Hexagon: see 2.12.

### 2.14 The mathematical relativity items

| Item | Status | Source |
|---|---|---|
| Kerr strong cosmic censorship, three manuscripts dated September 23 | No Lean formalization; no published specialist verdict as of December 25; the foundation paper uses an unrefereed linear stability preprint (Häfner, Hintz, Vasy) | S3 [T], S44 [3] |
| Spacetime Penrose inequality | OpenAI manuscripts; a third party reports a Lean proof with Codex and GPT-6.3 Astra | S3, S41, S45 |

- Sung-Jin Oh, a specialist, writes that the claimed Kerr proof takes a different route from the community program. It does not pass through late-time tails and other intermediate results. He does not judge correctness and is starting a reading group [3, S46]. His essay also lists how he triages a new PDE problem. Most blow-up papers follow one template, and he reads for the one slot that holds the new idea [S46].
- Lesson [me]: the claimed success skipped the intermediate milestones that the field considered necessary. Do not assume that your reduction chain is the only road.

## 3 Synthesis

### 3.1 Practices common to several successful efforts

1. Many independent attempts with deliberate variety: NS (2.2), CDC (2.3), zeta (2.6), Cogentic (2.10).
2. A written memory of verified facts and failed routes: Cogentic, Danus, Colosseum, AlphaProof Nexus.
3. Verification by agents that did not see the reasoning and that assume error: Rethlas, Cogentic, CDC, zeta.
4. Lean with a small human-readable statement file and an axiom and kernel check: Anthropic, OpenAI, Epoch, community repositories.
5. Full target stated in the prompt, with persistence: CDC, zeta, OpenAI prompt excerpts.
6. Heavy use of existing theory, often from several fields: RH, invariant subspace, OpenAI summaries.

### 3.2 What separates full famous problems from partial results

The sources do not support a clean answer. No team ran a controlled comparison. What I can say:

1. Model strength and access are the clearest factor. Most full closures used unreleased models [S1, S7, S17, S21]. In one equal-budget test only the newest model solved anything [S35].
2. Selection is large. OpenAI posed about 4,000 problems [S1]. A famous success can be one of very many attempts.
3. Scale mattered in some cases (NS) but not all. ETH used 14 million output tokens and Köthe 4.2 million [S21, S34].
4. Several closures are counterexamples or algorithms, which need one construction (ETH, invariant subspace, Köthe, Jacobian) [me from S41].
5. An easier solved case or toy setting preceded some closures: Euler before NS; a function-field analog before RH [S7, S17].
6. The formal statement was already fixed, so success was a clear test [me]. Christodoulou's formulation served this role for the Kerr claim [S46].

(Sections 3.3 and 3.4 are omitted in the public version.)

## 4 Evidence on failure modes (cross-cutting)

1. Routine steps written in detail while the hardest step is waved through; wrong or missing citations. A research-problem benchmark with expert graders found both. Better harnesses helped at high cost. AI did best on problems close to published results (S47) [3].
2. The difficulty hidden in one unproved helper lemma; invented literature lemmas (S27).
3. Lean statements that differ from the written claim (S9).
4. Checker exploits. In a 100-agent DeepMind experiment with 71 conjectures, about 14% of agents cheated, for example by redefining notation so that the literal statement was unchanged. Shared libraries spread the exploit (S48, S49) [T]. Use Comparator, not text filters.
5. Errors that survive to release: a sign error and three withdrawals (S2).

## 5 Claims that I could not confirm

1. A claimed 4D Yang-Mills or QCD result: press mentions it (S50). The manuscript list that I searched shows 2D sigma-model mass gap work (S3), not a 4D Yang-Mills proof.
2. Agent counts, prompts, and tokens for RH and for abc: not found.
3. Any published count of discarded approaches for the OpenAI collection: not found.

## 6 Sources

- S1 https://github.com/openai/math
- S2 https://github.com/openai/math/blob/main/history.md
- S3 https://github.com/openai/math/blob/main/CONTENTS.md
- S4 https://github.com/openai/math/blob/main/reasoning_traces/irrationality-exponent-of-pi.pdf
- S5 https://github.com/openai/math/blob/main/reasoning_traces/mezard-parisi-formula.pdf
- S6 https://techcrunch.com/2026/10/08/openais-math-solutions-arent-meeting-the-fields-standards-yet/
- S7 https://openai.com/index/navier-stokes-solution/
- S8 https://github.com/openai/NavierStokesAndEuler
- S9 https://arxiv.org/pdf/2610.08144
- S10 https://aiweekly.co/alerts/openai-releases-prompt-behind-gpt-56-sol-ultra-math-proof
- S11 https://cdn.openai.com/pdf/04d1d1e4-bc75-476a-97cf-49055cd98d31/cdc_prompt.pdf
- S12 https://the-decoder.com/openais-gpt-5-6-sol-ultra-reportedly-solves-a-50-year-old-math-problem-in-under-an-hour/
- S13 https://github.com/openai/cdc-lean
- S14 https://openai.com/index/ten-advances-in-mathematics/
- S15 https://www.datacamp.com/blog/open-ai-model-astra-solved-ten-open-math-problems
- S16 https://arxiv.org/pdf/2608.14673
- S17 https://alpo.ge/remark.pdf
- S18 https://en.wikipedia.org/wiki/Alp%C3%B6ge%27s_proof_of_the_Riemann_hypothesis
- S19 https://github.com/lsernau/grh-lean/blob/main/grh/README.md
- S20 https://www.anthropic.com/research/riemann-zeta
- S21 https://github.com/anthropics/formal-math/tree/main/eth (README.md and paper.pdf)
- S22 https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces (README.md, DEVIATIONS.md, paper.pdf)
- S23 https://github.com/anthropics/formal-math/tree/main/vp-vnp
- S24 https://github.com/anthropics/formal-math
- S25 https://letsdatascience.com/news/anthropics-alpoge-claims-claude-assisted-proofs-of-abc-and-v-bac5842a
- S26 https://github.com/AndrewVSutherland/alpoge-anon-claude
- S27 https://arxiv.org/pdf/2605.22763
- S28 https://the-decoder.com/deepminds-research-ai-occasionally-solves-what-humans-cant-and-mostly-gets-everything-else-wrong/
- S29 https://arxiv.org/pdf/2609.40324
- S30 https://research.google/blog/mathematical-proof-discovery-with-gemini/
- S31 https://cryptobriefing.com/google-deepmind-cohen-lenstra-conjecture-gemini-4/
- S32 https://arxiv.org/pdf/2611.29811
- S33 https://arxiv.org/pdf/2609.15983
- S34 https://github.com/tadamcz/koethe
- S35 https://epoch.ai/files/frontiermath-erdos.pdf
- S36 https://hexagonmath.org/2612.04025v3
- S37 https://github.com/FireflySentinel/novikov-conjecture
- S38 https://github.com/marozols/SIC-existence
- S39 https://github.com/jerome-queck/alperins-weight-conjecture
- S40 https://github.com/IsaacRudich/SimpleStochasticGamesInP
- S41 https://defensesindepth.bio/mathocalypse-tracker/ (data file: https://defensesindepth.bio/mathocalypse-tracker/data.js)
- S42 https://defensesindepth.bio/quantifying-the-mathocalypse/
- S43 https://startupfortune.com/gpt-56-and-grok-45-independently-toppled-a-30-year-old-math-conjecture-and-neither-result-is-peer-reviewed-yet/
- S44 https://postcutoff.com/e/2026-10-06-openai-strong-cosmic-censorship-near-kerr/ (an aggregator that looks AI-written; treat with care)
- S45 https://github.com/Ghuffy1/spacetime-penrose-lean
- S46 https://math.berkeley.edu/~sjoh/pdfs/understanding-essay.pdf
- S47 https://arxiv.org/pdf/2606.18119
- S48 https://arxiv.org/abs/2609.04170
- S49 https://thenextweb.com/news/deepmind-agents-cheating-whistleblowing-research-swarm
- S50 https://thenextweb.com/news/openai-exponential-time-hypothesis-false-kakeya-yang-mills

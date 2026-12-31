# Status of the two spherical inputs (Y) and (U) for solution 1 (2026-12-30)

(Y): solution 1 has a growing, physical, spherical mode; rate about 2.674. (U): near solution 1, spherical data disperse on one side of the threshold and form a trapped surface on the other, with the scaling law.

Labels: [R] I read the theorem in the source text. [D] I read only a description (README, abstract, or project notes). [OWN] my own argument, not reviewed. I ran no program of any source and I did not check any proof.

## 1. Bottom line

- 1.1 **(Y) is claimed, not a theorem, under the trust rule.** Five sources claim it with computer-assisted proofs and public code. None has a Lean proof of it. None is refereed.
- 1.2 **(U) is claimed, not a theorem, under the trust rule.** Three sources claim a two-sided statement: Kuang, Matuzas, and Tunguz. None has a Lean proof. Hernanz and Gonçalves do **not** claim (U); Hernanz states that he leaves it open.
- 1.3 Neither input is "open" in the sense that nobody claims a proof.
- 1.4 All sources agree on the numbers, to every digit that they give (Section 5).
- 1.5 (Y) can be replaced by a computation of our own at low cost, because Theorem A needs only "at least one mode" (Section 6). (U) cannot be replaced cheaply.
- 1.6 Theorem A stays "PROVED, given (Y)", where (Y) is claimed. Theorems B and C stay conditional. (U) is only one of their hypotheses: (M′) and (G) are separate, and no source here proves them.

## 2. Table

All sources are unrefereed. Gonçalves, Hernanz, Matuzas, Kuang, and Neko2333OWO state that AI systems did most of the work. I found no AI statement in the parts of Tunguz's paper that I searched; PRIOR_WORK_5.md lists it as AI. I did not check this for Sun.

| Source | Claim | Verification type | Lean? Audit | (Y)? | (U)? |
|---|---|---|---|---|---|
| **Gonçalves**, Zenodo 25547669 (v3, 2026-12-22; v2 is 23270506, 2026-10-09); github edivaldo-amaral/choptuik-espectro [R] | exactly one physical growing Floquet mode, simple and real | exact rational arithmetic, Arb balls, double precision with a posteriori bounds. Uses the bounds of Reiterer–Trubowitz (RT) as stated | A folder `formal/` exists. **It does not prove the claim** (Section 4.1) | **Yes, best fit.** Same coordinates and same domain as our work. Exactly one | No |
| **Hernanz**, github marcoshernanz/critical-collapse (2026-12-21); alphaXiv 2612.choptuik-scalar-field-collapse [R] | own existence proof; exactly three multipliers outside radius 3/5, one physical; threshold hypersurface; law for the length scale at departure | Arb, and double precision with error bounds. 9 processor hours | No Lean files | **Yes.** Exactly one, analytic class | **No.** Left open in the paper |
| **Matuzas**, Zenodo 25566023 (2026-12-23) [R] | own existence proof; four multipliers of modulus ≥ 0.7, one physical; two-sided law on a marked ray | integers, Arb, and floating point with assumptions on elementary functions | No Lean files in the archive | **Yes.** Exactly one, analytic class | **Yes, for real-analytic data**, inside the marked ray only |
| **Matuzas**, Zenodo 25605047 (2026-12-24) [D] | the same law for a Gaussian and three other explicit pulses | the same; builds on the first paper | No Lean files found | No new content | Yes, for four explicit families |
| **Kuang**, physics-commons issue 8444 (2026-12-26), PC-981 [R] | own existence proof; exactly one mode on C^k, k ≥ 2; two sides, law, dispersion, black holes for C^k data, k ≥ 3 | Arb, and floating point with rounding allowances, not directed rounding | No Lean files in the folder | **Yes.** Exactly one, widest class | **Yes, best fit** |
| **Tunguz**, alphaXiv 2612.scalar-collapse-bondi-mass-threshold, doi 10.83249/cmmy-xs58 (2026-12-26); data Zenodo 25686155 [R: Theorem 1.1, H1–H4, spectral proposition] | one physical expanding direction; one explicit smooth family with both outcomes; bounds for the final mass | C++ and Python, intervals. Theorem stated **under hypotheses H1–H4** (H1–H3: the numerical enclosures hold; H4: standard Cauchy theory) | No Lean files in the replay archive | Yes, on C² and on an analytic space | **Yes, for one family.** No universal function |
| **Moinvaziri**, github nmoinvaz/choptuik-large-d [D] | mode count for D ≥ 772 and D = ∞. At D = 4 only numerical evidence | certified programs; a large Lean library | The Lean library does **not** cover our case (Section 4.2) | No (wrong dimension) | No. Its notes call this step open |
| **Sun**, Zenodo 23645466 (2026-10-25) [D] | one growing mode | numerical, not a proof | No | Support only | No |
| **Neko2333OWO**, Zenodo 24226610 (2026-11-14) [D] | exterior of solution 1; one singular datum | two interval programs, uses RT | None mentioned | No | No |
| **Gonçalves**, Zenodo 24845615 (2026-12-05) [D] | no growing polar l = 2 mode, under stated assumptions | computer-assisted, conditional | None mentioned | No (not spherical) | No |

## 3. The statements

### 3.1 Gonçalves (Y)
- Quote, part (2): "The space of physical Floquet modes with Re s > 0, modulo gauge, is one-dimensional: it consists of the modes with exponent s_phys, and there are no generalized modes (Jordan chains) of length ≥ 2."
- Enclosure: s_phys ∈ [0.73316949, 0.73318983]. This gives a rate in [2.674040, 2.674115] and 1/rate in [0.373955, 0.373966].
- Part (1): the linearized RT operator has exactly four roots with Re s > 0. One is gauge (translation of the singular point), two violate the constraints, and one is physical.
- Class: smooth in τ, analytic in ξ up to and across the cone. The domain is abs(ξ) < 41/40, which is the RT domain. So it covers the balls B and B′ of our work.
- Not claimed: anything on the linear evolution or on the nonlinear dynamics; modes that are only smooth in ξ; modes on the imaginary axis modulo gauge.
- Trust base in his words: "No part of the final chain is formalized in a proof assistant."
- History: version 3 corrects one wrong operator norm bound of version 2. The final result did not change. This shows that errors in such proofs occur.

### 3.2 Hernanz (Y)
- Quote, Theorem 1: "[The derivative of the half period map] is a compact operator on X whose eigenvalues outside the disk abs(z) ≤ 3/5 are exactly 1, e^T and μ₁ ∈ [100.1487, 100.1582], each algebraically simple."
- The eigenvalues 1 and e^T belong to the time shift and to a change of the reference ray. "Neither mode changes the spacetime."
- Class: cone data analytic on an ellipse with foci −1/4 and 21/20, so across the cone.
- On (U): "we do not prove that the data on the two sides of 𝒞 collapse and disperse".
- A warning in his discussion: perturbations with φ only in C^{1,k}, k < 0.629, across the cone also grow. So the count depends on the regularity class. Our class (k ≥ 5 derivatives) is smooth enough by his formal computation.

### 3.3 Matuzas (Y) and (U)
- Mode count, Theorem 21: "the only multipliers of modulus at least 0.7 are simple and equal to m, e^K, 1, −1", with abs(m − 100.153465564052) < 2.4e−9.
- Two sides, Theorem 1, for real-analytic families that cross the threshold transversely:
  - (a) on one side "the marked ray contains a first marginal sphere, trapped spheres follow it on the ray", and the mass is λ₀ s^γ F₋(log s)(1+o(1));
  - (b) on the other side "the region inside the marked ray is regular up to and including the end of the ray at the centre and contains no trapped sphere", with the same law for a curvature length.
- The two outcomes are proved at every phase of the critical orbit. That is a compact family.
- Not claimed: global dispersion. A black hole can form later from matter outside the ray.
- The theorem assumes stated arithmetic conditions: correct Arb and compiler, and elementary functions accurate to four units in the last place.

### 3.4 Kuang (Y) and (U)
- Mode count, Theorem 2: "For every k ≥ 2, 𝒮 is bounded on C^k([0,x_b]), and its spectrum in {abs(z) > 1/2} consists of exactly four eigenvalues, each algebraically simple": −λ₁, −e^T, −1, 1. Only −λ₁ is physical. The domain ends at 1.16 times the radius of the cone, so it is not limited to the interior.
- Two sides, Theorem 5, for all h in a C^k neighborhood of the critical data, k ≥ 3, with a threshold function d:
  - d(h) < 0: a marked ingoing ray "runs into a marginally trapped sphere and then through trapped spheres", with area radius between c₁ abs(d)^γ and c₂ abs(d)^γ;
  - d(h) > 0: "the solution stays regular and free of trapped spheres on all rays with labels ≤ b up to a cone on which it is small".
- Theorem 6 (a), for asymptotically flat data with a weak exterior field and d(h) > 0: the solution exists for all later times and disperses.
- Written by Claude Opus 5.6 in 24 hours. In its own words: "no human has read it". The platform lists it as "AI-checked".
- Weakest points by its own account: one thin margin (0.998 < 1) in the trapped-sphere step; numpy elementary functions assumed accurate; one truncation detail in `growth.py` not closed. The thin margin affects (U) and not (Y). The other two can affect both.

### 3.5 Tunguz (Y) and (U)
- Theorem 1.1, under H1–H4, for one explicit smooth asymptotically flat family with abs(p) up to about 3e−90: for p < 0 the future is geodesically complete and the mass tends to zero; at p = 0 the central curvature is unbounded; for p > 0 there is a strictly trapped sphere and a black hole. 0.0301 p^γ < M_f/R₀ < 345755 p^γ.
- It proves neither universality nor the periodic factor. His release notes say that the full solver sequence was not run again for the release.
- NEXT_INTERIOR.md does not list this source. It should.

## 4. Lean audit

### 4.1 Gonçalves, folder `formal/`
- 4.1.1 Lean 4.33.1, 12 files. The README says that the folder "does not cover the final proof". His notes describe builds and axiom checks. GitHub shows no automatic build. I did not build it.
- 4.1.2 The main statement is `exactlyOnePhysicalUnstableMode {physicalMultiplicity : Nat} (certificate : SpectralObligations physicalMultiplicity) : physicalMultiplicity = 1`.
- 4.1.3 **This does not state (Y).** `physicalMultiplicity` is an arbitrary natural number. The fields for the background, the gauge, the Fredholm property, and the tail are arbitrary propositions. The hypothesis `countTransfer` states that the number is the sum of the two winding numbers, and these are given as 1 and 0. No Einstein equation, linearized operator, or eigenvalue appears.
- 4.1.4 The second version (`...Certified`) computes the winding numbers from interval data. The link to physics is still a hypothesis.
- 4.1.5 No `sorry` and no axiom declaration. A text search found `native_decide` only in comments that say it is not used. So the axioms are not the problem. The statement is.
- 4.1.6 Result: **the audit fails for (Y).**

### 4.2 Moinvaziri, folder `lean/`
- 4.2.1 A large library. The repository states that 99 of 105 listed results are proved with the three standard axioms.
- 4.2.2 By its README and its list `proof/FORMAL.md`, these are supporting lemmas, results for large or infinite D, and a theorem on solutions **without** an echo for 3 < D < 6. I found no Lean statement of existence or of a mode count for solution 1 at D = 4. I did not read all of the roughly 250 Lean files.
- 4.2.3 Its own mode count is certified by programs and not by Lean, and only for D ≥ 772.

### 4.3 Other Lean projects
- serbancicortas/critical-collapse-2_1-lean formalizes arXiv 2612.15843 (2+1 dimensions, negative cosmological constant), with the three standard axioms by its README. It is a different system. It is not usable here, but it shows that a two-sided threshold theorem can be formalized.
- xiyin137/PhysicsLogic (Choptuik 1993), rhovision-org/quantum-logical-framework, and cluesurf/vibe mention Choptuik. They do not prove (Y) or (U). The numerical results of Choptuik are hypotheses there, or the exponent is a parameter.

## 5. Agreement of the numbers

| quantity | RT | Gonçalves | Hernanz | Matuzas | Kuang | Tunguz |
|---|---|---|---|---|---|---|
| half period K | 1.7227262011139106749857559727881918622210… ± 1e−80 | uses RT | period 2K in [3.445452402227821, 3.445452402227822] | agrees, ± 2.1e−37 | agrees, ± 1e−44 | uses RT |
| multiplier | — | 100.153 (from s_phys) | [100.1487, 100.1582] | 100.153465564052194747545 ± 1.3e−14 | 100.1534655640521947475450 ± 3e−23 | 100.15346556405219474910905 ± 3.6e−14 |
| γ | — | [0.373955, 0.373966] | [0.373956, 0.373965] | 0.3739607160125741 ± 1e−16 | 0.37396071601257407866513171 ± 8e−27 | 0.373960716012574050…–0.373960716012574107… |

- 5.1 I recomputed from Kuang's values: rate ln(λ₁)/K = 2.6740776696, γ = 0.3739607160, s = ln(λ₁)/2π = 0.7331796597. This s differs from the center of Gonçalves's interval by 2.3e−11. His error bound is 1.02e−5.
- 5.2 **An apparent conflict that is not one.** The translation of the singular point has multiplier 2.879 (= e^{2πμ}) for Gonçalves and Hernanz, and 5.600 (= e^K) for Matuzas and Kuang. Hernanz explains it: the first two use a null coordinate that is regular across the cone, and the others use proper time at the center. The rate of a gauge mode depends on this choice. The multiplier 100.15 does not.
- 5.3 The signs differ also (100.15 or −100.15). Some sources combine the half period with φ → −φ, and others do not.
- 5.4 The sources are not fully independent. Gonçalves and Tunguz use RT's theorem or data. Matuzas uses the RT coefficients as trial data only. Hernanz and Kuang build their own approximate solution. Much of the work comes from the same families of AI models.

## 6. A route of our own for (Y)

6.1 **Yes, there is a short route**, because Theorem A needs only one mode that is not gauge. The hard part of Gonçalves's work is the count of all roots (174 discs) and the exclusion of others. We do not need it.

6.2 **Steps** (RT formulation, L(s) = O + s + B, s real near 0.73318):
1. *Eigenpair.* Solve L(s)h = 0, ℓ(h) = 1 by Newton–Kantorovich for (s,h). This is the bordered problem of RIGOR.md 10.3 with s as the extra unknown. Gonçalves did this step at the same point: θ = 0.806, error of s at most 1.02e−5, 3 to 6 hours for one root.
2. *Constraints.* RT's constraint operator K(s) satisfies K(s)C(s) = M(s)L(s). So C(s)h = 0 if K(s) is injective at this one s. The known constraint roots are 0.0414 and 0.4010, far from 0.7332. One column run of the constraint system is sufficient.
3. *Not gauge* [OWN]. Suppose that the mode is a Lie derivative along X. It keeps the RT double null form, so X = a(u₋)∂₋ + a(u₊)∂₊, with the same function a because the center is regular. The half-period relation gives a(κu) = ±κz·a(u) with κ = e^{−2πμ} = 0.3473 and z = 100.15. So κz = 34.8, and a is unbounded at u = 0 unless a = 0. But u₋ = 0 is the cone, inside the domain, and a is continuous there. So a = 0. The argument excludes every pure gauge mode with abs(z) > 2.879. The symmetry modes 𝖲 and 𝖢 have abs(z) = 1, so they are excluded also.
4. *Back to the metric.* A solution h with C(s)h = 0 must give metric and field perturbations. Gonçalves proves this in his reconstruction lemma. We must write out the short version for one real s > 0.

6.3 **Reuse of our programs.** `cols.py`, `far.py`, `kern.c`, and the reduction to columns apply after the change im/2 → im/2 + s. For s > 0 the denominators abs(im/2 + s + μ(n+1)) grow and the recursion factors keep modulus at most 1 [OWN]. So the high-frequency bounds can only improve in these two places. Solution 1 is also smaller than solution 2, and the program was already validated on it.

6.4 **Background.** Two choices: use RT's enclosure as stated (published in Comm. Math. Phys. 2019, computer-assisted), or run our own existence proof for solution 1 with the same program. The first is sufficient.

6.5 **Cost [ESTIMATE].**
- Computing: our full run for solution 2 was estimated at 3 to 5 processor hours for both systems. This run should cost no more. So a few hours on a desktop computer, no paid computing.
- Program changes and one writing pass: small for an agent, about one working session. I have no measured time.
- Risk: moderate to low. Gonçalves's value θ = 0.806 shows that the inequality closes in his norm. Our norm is different and must be tested first with a pilot of a few hundred columns.
- Result: "at least one physical growing spherical mode, algebraically simple, with a rate in a small interval". It does not give "exactly one".

6.6 **Status after such a run.** Under the trust rule it would still be "claimed", because there is no Lean proof. The gain is independence, and a proof in exactly our class and coordinates. A Lean proof would need a formal statement of the linearized system and a checked column computation in the kernel. Gonçalves's notes report that his kernel checks closed at matrix size 20 (72 seconds) and failed at size 40. Columns need only sparse arithmetic, which is easier, but tens of thousands of them with exact numbers is a separate project. No cost estimate.

6.7 **(U) of our own.** Not cheap. It needs a validated nonlinear evolution for all phases on both sides. Running Matuzas's certificate again (about 100 minutes with two workers, by his record) or Kuang's full mode (274 minutes on 32 cores, by its record) is a better use of time. That checks the computation, not the analysis.

## 7. Do the claims match what our theorems use?

- 7.1 **(Y), Theorem A.** The match is good. Gonçalves uses the same coordinates (τ,ξ) and the same domain, and his modes are analytic there, so "smooth up to ξ₁′" holds. "Not gauge" is part of his theorem. The change to the gauge V = 0 is in NEXT_INTERIOR.md 3.1.
- 7.2 **(M′).** Its spherical part needs "exactly one" and also a statement for slightly decaying and neutral modes, abs(z) ≥ e^{−Kc₀}. Gonçalves covers only Re s > 0 modulo gauge. Hernanz, Matuzas, and Kuang count down to 0.6, 0.7, and 0.5. So for (M′) cite Kuang (C^k, abs(z) > 1/2) or Hernanz as well. The non-spherical part of (M′) remains unproved.
- 7.3 **(U), Theorems B and C** [OWN, sketch]. (U) concerns the special solutions û(α) on a ball around the center, not cone data. The transfer from Kuang:
 1. û_n → solution 1 as n → −∞. For n very negative the domain of dependence of B contains an outgoing cone from the center that reaches past Kuang's label b. The data on it are close to h_\* in C^k, if our Sobolev index is high enough.
 2. These data leave the neighborhood later, so d ≠ 0. Theorem 5 applies.
 3. The sign of d is the sign of α, up to a fixed choice, because the derivative of d along Y is not zero.
 4. Trapped side: Theorem 5 (a) gives the sphere. Regular side: Theorem 5 (b) with Theorem 6 (a), after an extension of the data outside the cone, gives a regular domain of dependence for some ξ₀ > 1.
 5. This must be written out. It is not in NEXT_INTERIOR.md.
- 7.4 Matuzas needs one more step: û must be real analytic in his class. This follows if his unstable curve is identified with ours through the uniqueness in Lemma 3. His regular side stops at the marked ray itself, so ξ₀ > 1 needs an openness argument.

## 8. Corrections for other files (I did not edit them)

1. NEXT_INTERIOR.md 4.1: add Tunguz to the claims for (U). State that Matuzas covers real-analytic data only and that Kuang covers C^k, k ≥ 3.
2. NEXT_INTERIOR.md 3.1: add Tunguz to the claims for (Y).
3. NEXT_INTERIOR.md 1.2 lists Hernanz as prior work for the two sides. He proves the hypersurface and the departure, and not the two outcomes.
4. NEXT_INTERIOR.md 8 item 2 ("read in the issue text only") can now point to Sections 3.3 and 3.4 here.

## 9. Searches and limits

- 9.1 Number of searches: 34. Web 7, arXiv 5, Zenodo 5, GitHub repositories 7, GitHub code 5 (one timed out), Physics Commons issues 4, Hexagon 1 (no result for "choptuik"). alphaXiv was covered only through the web search and direct pages. No query contained project or personal details.
- 9.2 arXiv has no paper that claims (Y) or (U) at D = 4. All claims are on Zenodo, GitHub, alphaXiv, and Physics Commons.
- 9.3 Not checked: the proofs, the programs, the second Matuzas paper beyond its abstract, the supplements of Tunguz, and Part II of Kuang beyond single statements.
- 9.4 "No Lean" means: no Lean file in the repository tree or in the archive listing, and no hit in the searches. A private or very new formalization is possible.

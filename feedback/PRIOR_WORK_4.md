# Prior-work search 4: vacuum naked singularities and all current results (2026-12-30)

## 0. How to read this file

- [R] = I read the cited statement in the source. [A] = abstract, README, or record page only. [T] = title only. [I] = my inference, no second reader.
- Ratings: **none found / partial / large / fully anticipated**. "None found" means "not found in the searches listed", not "new".
- I checked no proof. Sources marked AI are produced mainly by AI systems and are not refereed.
- Earlier files: LIT.md, PRIOR_WORK.md, PRIOR_WORK_2.md, PRIOR_WORK_3.md. I repeat an old item only if its status changed.

### 0.1 Summary

| topic | rating | most important items |
|---|---|---|
| A. Vacuum | **large** for exterior instability; none found for smooth vacuum naked singularities | Zhou (Zenodo 24355964); Physics Commons 11840; repository arhamzahid235711/vacuum-naked-singularities; survey by Shlapentokh-Rothman (2025), Section 4.5 |
| B. Random data, shy sets | **none found** for the probability statements; partial for the mechanism | Li 2508.07655 (Baire); Cicortas 2605.19143 (open and dense, 2+1) |
| C. Amplitude monotonicity, sharp transition | **partial** | the threshold items of PRIOR_WORK_3.md; Cicortas–Rodnianski 2612.15843 |
| D. Classification of first singularities | **partial** | Cicortas–Kehle–Shlapentokh-Rothman–Van de Moortel, draft of 2026-10-30; the draft "Vanishing mass ratio and globally naked singularities" cited there |
| E. Li–Liu, non-spherical cones | **partial to large**; no erratum found | Zhou again; An–Wu 2609.04723 |
| F. Strong censorship | **large** for SCC.md Theorem 1 | **Luk–Oh 1501.04598, Theorem 1.10** |
| G. Running tasks | mixed, see Section G | nmoinvaz/choptuik-large-d; Jaramillo–Vasset–Ansorg 0712.1741; Xu 2512.06918; Physics Commons 8757 |

### 0.2 Corrections that our files need

1. **SCC.md 1.8** ("no earlier statement of Theorem 1") must change. Luk–Oh 2015 has the linear theorem with polynomial weights, also from **one** ray. See F.1.
2. **CONE_GENERAL.md 1.2** ("no other instability theorem with a non-spherical N") must change. Zhou claims one, for vacuum cones. LIT.md 3.1 item 2 already listed it.
3. **CONE_GENERAL.md uses An–Wu's estimates.** Zhou's appendix claims wrong coefficients in An–Wu 2609.04723 (equation (2.19) and the proof of its Proposition 2.3) and in Rodnianski–Shlapentokh-Rothman. Check them before use (A.5).
4. **WCC.md 2.6.3 and 4.6** propose a linear transport computation on the vacuum cones. Physics Commons 11840, Theorem 3, claims it. Do not start it without reading that text.
5. **NOLIMIT.md, LIMITS.md, SHARP2.md:** the input called (X) has a second, independent source with earlier dates (D.1). Cite both.
6. **LADDER.md:** the state μ = 1/2 on the cone and the exponents −1 ± i√3 are already in the public repository, as Wyman's solution IIa (G.1).

---

# A. Vacuum (highest priority)

## A.1 The two questions

**Question 1. Can a smooth (C^∞ or high C^k) vacuum solution in 3+1 dimensions have such a naked singularity? OPEN.**
- The expert who built the examples lists it as open in 2025. Shlapentokh-Rothman, C. R. Mécanique 353 (2025) 379, doi 10.5802/crmeca.284, Section 4.5 [R]: "**Can one construct naked singularities arising from smooth, or even C² initial data?**"
- I found no later construction, no nonexistence theorem, and no announcement. The AI repository on this subject (A.3.2) perturbs the rough solutions to smooth data *without* a singularity. So it does not answer the question.
- Numerical work on vacuum critical collapse does not give one clean candidate. The threshold solutions are only approximately echoing and not unique (A.4).
- In other settings: smooth naked singularities are proved for Einstein–Euler (Guo–Hadzic–Jang 2112.10826) and, with C³ data, for a scalar field in 2+1 dimensions (Cicortas–Rodnianski 2612.15843).

**Question 2. Are the vacuum cones unstable under exterior perturbations? CLAIMED for a restricted class, not refereed, and open in the refereed literature.**
- Survey 2025, same list [R]: "**It will be interesting to study both the stability and instability problems of the solutions produced by Theorem 9.**"
- Zhou (November 2026, AI) claims trapped surfaces for arbitrarily small outgoing shear, and a dense G_δ set of such outgoing data, with the incoming cone fixed.
- I found no refereed or arXiv proof. An–Wu 2609.04723 treats only the scalar field. An–Wu 2607.07134 calls the vacuum background "more limited" in available information [R].

**Plain meaning.** Nobody has a smooth vacuum example, even as a claim. The statement "outside noise destroys the known rough vacuum examples" is already claimed in public. Our possible addition is the probability version, sharper exponents, or fewer assumptions, and not the instability itself.

## A.2 Exact regularity statements (quoted)

Notation of the sources: v̂ is the regular outgoing coordinate, v̂ = 0 is the past cone of the singular point, κ > 0 is the self-similar exponent.

| source | statement |
|---|---|
| Rodnianski–Shlapentokh-Rothman, arXiv:1912.08478 (Ann. of Math. 198 (2023) 231), Theorem 1, item 3 [R] | "There exists a constant c>0, independent of ε and N, so that we have g_{μν} ∈ C^N(M∖{v̂=0}), g_{μν} ∈ C^{1,cε²}(M), and (g_{μν}, ∂_{v̂}g_{μν}) ∈ C^N({v̂=0})." |
| same, Remark after Theorem 1 [R] | "χ̂_{AB} is only Hölder continuous as v̂→0 and the curvature component α satisfies ‖α‖_{L²} … ∼ v̂^{−1+cε²}" |
| same, Remark 3.2, equation (3.2) [R] | "we have the estimate γ(0) ≤ 2κ/(1−2κ). In particular, even though a κ-self-similar solution is smooth for {v̂>0} it will have limited regularity if we include the hypersurface {v̂=0}." Here the metric is C^{1,γ(0)} |
| same, Remark 3.3 [R] | The restriction to small κ "is, in principle, just an artifact of our method of proof and, in view of the regularity constraint (3.2), it is an interesting problem to construct solutions where κ is allowed to be as large as possible." |
| same, footnote 10 in Section 3.3 [R] | "this loss of regularity appears to be a genuine feature associated to the construction of κ-self-similar solutions which become small away from the cone {v̂=0}. Thus, to construct more regular naked singularities, one must either deviate from solutions based on κ-self-similarity or give up on obtaining smallness away from {v̂=0}." |
| same, footnote 10 [R] | "α_{AB} is not in L²_v and cannot be controlled directly by energy estimates" |
| Shlapentokh-Rothman, arXiv:2204.09891, Theorems 1.1 to 1.3 [R] | "If we include {v=0} then there exists an s>0 so that the metric is C^{1,s}_{v̂}C^N_{u,θ^A}." |
| same, Remark 1.2 [R] | "The spacetime produced by Theorem 1.3 does not arise from smooth characterstic data" (spelling of the source). "The only singular behavior is in the null direction where the metric is C^{1,s} for some s>0." |
| same, Section 1.4.1 [R] | "even in the event that Ω^{−1}χ̂ extends continuously to {v=0}, generically it will be at most O(ε)-Hölder continuous." |
| Survey 2025, Section 4.2.2 [R] | "The best regularity in the v̂-variable we can expect for a κSS spacetime is C^{1,γ} for 0<γ≪1. This is compensated, however, by additional regularity in the u and angular variables as long as we make certain specific (non-trivial) choices of the shift vector b" |

**Is the low regularity forced or a choice?** Both parts have an answer in the source.
- *Forced inside the class:* for every κ-self-similar solution, the exponent is at most 2κ/(1−2κ). So a small rate forces low regularity.
- *A choice of method:* the smallness of κ ~ ε² is needed only for the proof.
- [I] From (3.2), a C^{1,1} or C² metric inside this class needs κ ≥ 1/4. Physics Commons 11840 states the same bound. No existence theorem reaches this range.
- The source gives no sharp Hölder exponent for all angular derivatives, and I found no Sobolev statement except "α not in L²_v".

**The word "twist" has two meanings.** Do not mix them.
1. *Twisted self-similarity* (Shlapentokh-Rothman, 2205.11715): the scaling vector field winds around the null generators of the cone, because the shift b is not zero there. This is the mechanism of the vacuum examples. Without it (b = 0 on the cone) the cone is a Minkowski cone.
2. *Twist of the axial Killing field* in axisymmetric numerics (A.4): it allows the second polarization.

## A.3 New claims about these solutions

### A.3.1 Zhou, "Trapping the vacuum naked singularity"
Zenodo 24355964 (2026-11-18); GitHub OctopusTide/vacuum-naked-singularities (2026-11-13); anaphos.com/naked-singularities. 471 pages, AI. [R: introduction, scope section, most of the errata; not the proofs]

- *Main theorem.* For all ϑ, δ, ρ > 0 there are data equal to the background on the singular cone and on the corner sphere, with shear difference at most ϑ in L^∞ and in Ḣ^{1/2}. They differ from the background only in a collar 0 < v̂ ≤ min(ϑ,δ). The development contains a closed trapped surface with −u ≤ ρ.
- *Genericity.* In a Fréchet space of outgoing data with **fixed** incoming data, a dense G_δ set of data has trapped surfaces that accumulate at the singular point.
- *Method.* The iteration of An–Wu, with a pulse carried by the flow of the shift, and An's anisotropic mechanism.
- *Limits stated by the author.* Only seeds whose shift flow has a source inside the band. Only small ε. No perturbation of the incoming cone or of the interior. No statement on null infinity. No Cauchy data. The result on the asymptotically flat cone uses extra assumptions on the cited construction.
- *Not contained:* a probability or shy version, a sharp exponent, large κ, and generic interiors.
- **Overlap: large** with the vacuum plan of WCC.md (step L4) and with CONE_GENERAL.md in aim.

### A.3.2 "Vacuum naked singularities and complete future null infinity"
GitHub arhamzahid235711/vacuum-naked-singularities (created 2026-12-26, last push 2026-12-27). AI, about 200 pages. [R: README, target file, status file, part of the theorem file]

- *Claim.* For two families of small axial twist, smooth constraint-preserving cone data converge to the rough data. The norm is the supremum of the normalized cut metric plus a ray-wise weighted L² norm of the shear. The smooth developments have complete future null infinity.
- So the instability here is toward **no singularity**, not toward trapped surfaces. The interior is repaired near the singular scale.
- The repository title says "formally verified". The README says "No machine check here covers the full Einstein evolution", and that all reviews are internal AI reviews.
- **Overlap: partial.** Nobody in this project has this statement.

### A.3.3 Physics Commons issue 11840, problem PC-7 (weak censorship in vacuum), 2026-12-28
AI (Gemini), accepted there with status "AI-checked". The submitter writes that the derivation was not reviewed in detail. [R: result section of the solution file; proofs not checked]

1. *Theorem 1.* Exact divergence identities for the constraint on the cone, with no smallness. κ ≥ 0 always. κ = 0 forces the shift to be a rotation. Claims a counterexample to the literal Proposition 2.6 of 1912.08478.
2. *Theorem 2.* Mass ratio μ ≥ 4κ to leading order for small twist. An explicit family of **smooth cone data** for all κ in (0, 1/2], which crosses κ = 1/4. No spacetime is constructed from these data.
3. *Theorem 3.* The jump of the outgoing shear across the cone obeys an exact transport law. The mean-square growth is |u|^{−2κ}. At a zero of the shift without shear, the growth is |u|^{−4κ}.
4. *Theorem 4.* For the **linear** wave equation outside the cone, the mean-square threshold is the regularity of the background, 2κ/(1−2κ). For κ < 1/6 there is point-wise growth for smoother perturbations, up to 4κ/(1+2κ).
5. It says explicitly that full nonlinear instability, and spacetimes with κ ≥ 1/4, are open.

- **Overlap: large** with CONE_GENERAL.md Section 6.3 and with the planned linear computation in WCC.md 2.6.3 and 4.6.
- [I] Its κ is half of the κ in CONE_GENERAL.md. Compare the angular rates before any use. Its Theorem 3 gives growth at the shear-free poles. Our concern in CONE_GENERAL.md 6.3 is about noise near concentrated twist. These can both be true.

### A.3.4 Other vacuum items

| item | content | relevance |
|---|---|---|
| Zenodo 20993243, 21706736, 21706748 (Alneel, 2026) [A/T] | "scale law" proofs of both conjectures for vacuum | claim not verified; see LIT.md |
| hexagon 2612.04020 (2026-12) [T] | smooth vacuum data with a trapped sphere and arbitrarily small critical Sobolev norm on a ball | related to trapping at critical scaling |
| Physics Commons 6873 and 12532 (2026-12) [R: statement] | Problem: can smooth waves radiate almost all mass and still form a black hole? It cites the survey's question on smooth data as open | confirms question 1 is seen as open on 2026-12-24 |
| An–Zhang 1509.07956 [A] | Naked singularities in 5+1 vacuum by lifting a scalar field with exponential potential, partly numerical, asymptotically locally flat data | higher dimension only |
| Jay–Solanki–Joshi 2601.04152 [A] | Focusing condition that hides a singularity from null infinity | generator-wise tool, twist-free |
| Kadar–Kehrberger 2602.03963 [A] | Exterior stability up to the Cauchy horizon for wave maps and power nonlinear waves, given data regularity on the cone | the stability side in model equations |
| Zheng 2609.33168 [A] | Charged naked singularities from C^{1,α} data. The text says that the method is "considerably more robust" for extension to vacuum | no vacuum theorem |

## A.4 Announcements and numerical work

- **An's remark** (2401.02003) that the method has "the potential to be generalized to other Einstein field equations" (quoted in CONE_GENERAL.md). I found no An or An–Wu paper on the vacuum case up to 2026-12-30. An–Wu 2609.04723 says "The regularity of the inner Cauchy horizon remains open for these spacetimes" [R]. Its abstract offers "a framework for applications across Einstein systems".
- **Rodnianski–Shlapentokh-Rothman, remark in 1912.08478** [R]: solutions are stable under outgoing perturbations that vanish fast at the cone. "However, without the vanishing condition at v̂=0, one expects a generic sufficiently regular asymptotically flat perturbation to create an instability and result in trapped surface formation." So the instability was expected in 2019.
- **Cicortas–Rodnianski 2612.15843** [R]: the vacuum and Christodoulou examples "arise from low regularity initial data, and are not believed to be on the threshold between non-collapse and black hole formation."
- **Talks:** Fields Institute, May 2026 (18 titles read), and a graduate course by Shlapentokh-Rothman, January to April 2026. No title announces a vacuum instability or a smooth vacuum example. Abstracts were not available.
- **Numerical study of the twisted self-similar vacuum solutions themselves: not found.**
- **Numerical vacuum critical collapse** (possible smooth candidates):

| source | content |
|---|---|
| Baumgarte–Gundlach–Hilditch 2606.27431 [A] | Threshold solutions "approximately discretely self-similar, the self-similarity is not exact, and we find no evidence for a unique critical solution" |
| Pretorius 2612.21206 (2026-12-13) [A] | Speculative notes. The generic threshold needs axial twist. Twist-free critical solutions are unstable to the other polarization. Repeated bifurcation of the core |
| Adhikari and others 2607.10843 [T]; GitHub Adhikari-A/cc_vac_code_comp_26 | Comparison of three codes, twist-free |
| Sun, Zenodo 24212550 (2026-11-13) [A] | Centered Brill waves: finer tuning adds no fourth echo |
| Dias–Gundlach–Santos–Way 2610.22475 [A] | 4+1 vacuum: approach to the echoing Bizoń–Chmaj–Schmidt solution. This is the best numerical candidate for a smooth vacuum naked singularity, in 4+1 only |

## A.5 Claimed errors in the published papers

Zhou, Appendix A [R in part], and Physics Commons 11840 [R] list transcription errors in 1912.08478. The two lists overlap in one point: a missing term 2κ·div b in the constraint. Others by Zhou:
- the coefficient of the source term in the shear profile equation (Lemma 5.3) should be −1/4 and not −1/2; the same in **An–Wu 2609.04723 (2.19)**;
- a factor 1/2 in the equation for the corner value of η (Lemma 5.1); the same in the proof of An–Wu Proposition 2.3;
- the scope of Lemma 4.10.
Both texts say that the main theorems survive, in part with corrected data. I did not check any of these.

## A.6 Searches for A
- Forward citations read to the end: INSPIRE for 1912.08478 (16), 2204.09891 (13), 2205.11715 (4), 2401.02003 (16), 2607.07134 (6), 2609.04723 (5), 2609.15107 (3). OpenAlex since June 2024 for the exterior paper (28), the interior paper (14), twisted self-similarity (6), the survey (5). Semantic Scholar: 2204.09891 (21); all other calls were refused.
- arXiv: 11 author listings since June 2025, about 25 keyword queries.
- Web: 7 searches. GitHub: 11 repository queries, 6 code or issue queries, 16 queries inside Physics Commons. Zenodo: 5 queries. Hexagon: 5 queries. MathOverflow: 3. Two institute pages, one author page.

---

# B. WCC.md and SMOOTHNOISE.md

**Rating: none found for the probability statements. Partial for the mechanism.**

| item | what it proves | overlap |
|---|---|---|
| Christodoulou 1999 (math/9901147) [R before] | each exceptional datum has a two-dimensional space of data that meets the exceptional set only there | the directions depend on the datum. So this is not a single probe and does not give "shy" [I] |
| Liu–Li 1710.02922 [A] | direct proof, bounded variation | mechanism |
| **Li 2508.07655** (2025-08-11) [R] | interior and exterior instability at every regularity below the threshold. Remark: the good set is a dense countable intersection of open sets in the absolutely continuous class | **partial**: Baire category, not measure |
| An–Tan 2402.16250 [R: Theorem 9.1 remark] | "complex codimension 2 instability" in bounded variation, charged field | mechanism |
| Cicortas 2605.19143 [R] | 2+1, Λ < 0: naked data lie in the complement of an open dense set, in C^k for each k ≥ 2 | partial in aim, other dimension |
| Draft of 2026-10-30 (D.1) [R] | "Density alone is not a genericity statement"; no claim on codimension two in the absolutely continuous class, on openness, or on genericity in C¹ or smooth data | confirms that these cases are open |
| Goswami, Joshi, Malafarina 1202.6218 [A] | explicit class near homogeneous collapse: the data space is "evenly divided" between black holes and locally naked singularities | an opposite claim about size, for a special class and local nakedness. Cite it if we write on "almost every" |

- No source that I found uses prevalence, shy sets, Gaussian measures, or random data for naked singularities in any Einstein model.
- WCC.md Theorem 1 (two naked exteriors with one interior are close to order e): not found.
- SMOOTHNOISE.md Theorems A to C: not found.
- Singh–Zheng and Zheng (2605.16095, 2605.16235) claim stability at the threshold class. This bounds what noise of higher regularity can do. Our dispute with them is in SZ_CONFLICT.md.

*Searches:* INSPIRE lists since 2024 for math/9901147 (64), 1710.02922 (21), 2402.16250 (12), 2605.16095 (6), 2605.16235 (7), 2402.00062 (11), 2508.07655 (11), 2210.11325 (8). OpenAlex 2026 for 1710.02922 (13). arXiv: 5 queries. Web: 2. Zenodo: 1. GitHub: 4.

---

# C. W4_PROOF.md, ORDER2.md, SHARP2.md (and ALLORDER.md)

**Rating: partial. Nothing found that states our monotonicity, the fourth-order positivity, or countability of the singular amplitudes.**

PRIOR_WORK_3.md Sections 2, 3, and 6 remain valid. New or changed:

| item | content | overlap |
|---|---|---|
| Cicortas–Rodnianski 2612.15843 [R] | 2+1: explicit one-parameter families cross from regular to trapped, naked at λ = 0, C³ data. The picture of a codimension-one threshold is a conjecture there | partial, other dimension, explicit families |
| Koushiki–Goswami–Joshi 2512.20998 [A] | claims one dimensionless parameter decides collapse or dispersal for all massless fields, with a naked null singularity in between | partial in wording. It is a formal covariant argument; I found no theorem on amplitude lines |
| Physics Commons 8444 (known) and 11890 (2026-12-28) [R: statement] | 11890: mass law for a tiny black hole hit by an arbitrarily strong dispersing wave, near the known threshold | none for monotonicity |
| Zheng–Singh, An–Chen–He | no statement on amplitudes | none |
| Moinvaziri, repository | evolution near solution 2 is an open issue (1331) | our LEAD.md is not duplicated there |
| Clark–Pimentel 2612.11898, 2612.11914, 2612.11918 [A] | fluid collapse in many dimensions, spectrum | none |

- "Countable set of critical amplitudes" and "the threshold is hit once on each line": not found as a theorem.
- The constants 1/120, 3/20, and 0.399, and the form W₄, were not used as query strings, because they are not distinctive.

*Searches:* INSPIRE lists since 2024 for 0711.4620 (75), 2507.07636 (36), 1203.3766 (14), 1402.2984 (3), 1605.03893 (1), 2611.34283 (1), 2612.15843 (0), 2603.10378 (15). arXiv: 5 queries. Web: 1. GitHub: 6. Zenodo: 3.

---

# D. NOLIMIT.md, LIMITS.md, MINIMAL.md

**Rating: partial. The extension input has two independent sources. Classification, entropy bounds, and dimension bounds were not found.**

## D.1 The extension theorem: sources and dates

| date | source | statement |
|---|---|---|
| 2026-10-05 to 10-07 | GitHub serbancicortas/extension-principle-lean, with a draft [R: abstract, main theorem] | uniform blueshift bound in the triangle implies 2m/r → 0 uniformly and C¹ continuation. C¹ data. Lean check, with four results of Christodoulou as hypotheses |
| 2026-10-14 | An–Chen–Singh 2610.20468; An–Chen–He 2610.20469 | μ < 3/8; uniform blueshift, C¹ data, charged field |
| **2026-10-27 to 10-30** | **Cicortas, Kehle, Shlapentokh-Rothman, Van de Moortel, "Extension criterion for the spherically-symmetric Einstein–Maxwell-charged-scalar-field equations with absolutely continuous initial data"**, PDF on Cicortas's page [R: abstract, introduction in part] | blueshift finite **only on the terminal cone**, absolutely continuous data. The authors call it an AI-written working draft that is checked in Lean |
| 2026-12-20 | An–Chen–He 2612.33501 | the same hypothesis, independent method (blow-up at the mass scale and rigidity) |

- We cite only An–Chen–He. **Cite both groups.** The October draft predates 2612.33501 by about seven weeks.
- 2612.33501 uses rescaled limits and a rigidity theorem for limits that are stationary. This overlaps with the *method* of NOLIMIT.md 1.8 (compactness of rescaled interiors). It does not state our compactness theorem. It credits Kenig–Merle and Koch–Nadirashvili–Seregin–Šverák as inspiration [R].

## D.2 A naked singularity with vanishing mass ratio

- The October draft cites "**Vanishing mass ratio and globally naked singularities: A characteristic construction with absolutely continuous data**", unpublished research draft, 2026-09-23, prompted by Shlapentokh-Rothman. I found no public copy in one web search.
- As quoted there (Remark 1.4) [R]: absolutely continuous data exist with μ → 0 uniformly near the singular point, blueshift integral +∞, and no extension.
- **Consequences for us [I].** (i) Such a point is not self-similar with a fixed parameter. It is an example of the "no known limit" type for rough data, so it overlaps with DRIFT.md 1.7. (ii) It lies outside Li–Liu's hypothesis "2m/r does not tend to 0" and so outside SHEAR.md Theorem A. (iii) For smooth data, LIMITS.md 1.7 and DRIFT.md 1.5 should be compared with it. DRIFT.md 1.5 excludes such points only if the field rate has one sign.

## D.3 Other items

- Cicortas 2605.19143 [R]: in 2+1 dimensions every first central singularity has mass ratio tending to its limit value and infinite blueshift, with a quantitative lower bound. This is a full description of the kind that NOLIMIT.md wants. It uses a mass gap, and the October draft says that there is "no analogous gap" in 3+1 for absolutely continuous data.
- Singh, Princeton thesis (May 2025), Chapter 7, Propositions 31 and 32 [T; cited in the draft]. Not opened.
- Entropy or Hausdorff dimension of the naked set, minimal counterexamples, or recurrent blow-up limits for this model: not found.

*Searches:* INSPIRE lists for 2610.20469 (3), 2612.33501 (0), 2610.20468 (2), 2605.19143 (6). arXiv: 6 queries. Web: 3. GitHub: 6. Zenodo: 2. One author page.

---

# E. SHEAR.md, LILIU_HIGHER.md, CONE_GENERAL.md

**Rating: partial for SHEAR.md. Large in aim for CONE_GENERAL.md (An–Wu, and Zhou for vacuum). None found for the regularity mismatch in Li–Liu.**

- **Erratum or remark on the Li–Liu hypothesis (H⁷, H⁵, H⁵): not found.** I read the titles of all citing papers since 2024 (INSPIRE 21; OpenAlex 16 in 2026) and ran one web search for "erratum" and "correction". I searched the texts of Li–Li 2609.15107, Li–Li–Zhu 2609.23357, and An–Wu 2609.04723 for "Li–Liu", "erratum", "typo", and "gap in". They describe Li–Liu without any correction. References by number only can be missed.
- **Journal version.** J. Differential Geom. 120 (2022) 97–197, doi 10.4310/jdg/1641413698. It has 101 pages; arXiv v2 (2018-03-12) has 88 pages. The abstracts differ slightly at the start. The journal text was not compared. **So the published hypothesis can differ from v2. Compare the theorem before stating a gap.**
- arXiv v2 replaced the first version: v1 claimed a codimension statement for isotropic perturbations; v2 has first category for all perturbations (author's comment on the arXiv page) [R].

| item | content | overlap |
|---|---|---|
| Zhou (A.3.1) | non-spherical vacuum cones, trapped surfaces, dense G_δ with fixed cone | large in aim with CONE_GENERAL.md; no probability version |
| An–Wu 2609.04723 | nearly round self-similar cones, scalar field | as in CONE_GENERAL.md |
| Li–Li 2609.15107 [A] | interior non-spherical perturbations, all regularities below the threshold | complements SHEAR.md 0.6 (ii) |
| **Li–Li–Zhu 2609.23357** (2026-09-20) [A, R in part] | Einstein–Euler: C^{1,α} gravitational perturbations destroy the smooth fluid naked singularity. States that C^∞ or C² destabilizing perturbations are "still open even in the Einstein–scalar field system" | partial. A good citation for the status of the smooth problem |
| An–Yu 2610.21124; Li 2610.26320; Chen–Klainerman 2607.11236; Carruth 2608.11706 [T] | trapped-surface formation in other settings | none |

- Random or shy statements for shear: not found.

*Searches:* INSPIRE lists since 2024 for 1710.02422 (21), 1409.6270 (23), 2505.20766 (5), 2112.10826 (13), and the lists in A.6. OpenAlex: 1. arXiv: 3. Web: 1. Zenodo: 1.

---

# F. SCC.md

**Rating: large for Theorem 1 and Corollary 1.2. Partial for Theorem 2 and result 1.6.**

## F.1 The missed source
**Luk–Oh, "Proof of linear instability of the Reissner–Nordström Cauchy horizon under scalar perturbations", arXiv:1501.04598 (Duke Math. J.), Theorem 1.10** [R]. For spherically symmetric linear waves on fixed Reissner–Nordström:

> "If for some u ≤ −1 and for some integer α₀>0, we have ∫₁^∞ log^{α₀}(1/Ω)(∂_vφ)²(u,v)dv<∞, then ∫_{H⁺∩{v≥1}} v^{α₀}/log²(1+v) (∂_vφ)² < ∞."

- Remark 1.11 there removes the restriction on u.
- So "regular at **one** ray at the Cauchy horizon implies decay on the event horizon" is known in the linear case, with polynomial weights.
- [I] Finite transversal energy bounds every such logarithmic integral. So the theorem already gives decay faster than every polynomial weight, on fixed Reissner–Nordström.
- Luk–Oh I (1702.05715), Theorem 5.5, is the nonlinear version of the contrapositive with a polynomial lower bound (already in SCC.md).
- **What stays ours, as far as I found:** *exponential* decay, for the nonlinear system, from one ray. SCC.md lists 1501.04598 as "titles only". Read it and rewrite 1.1, 1.2, and 1.8.

## F.2 Other items

| item | content | overlap |
|---|---|---|
| **Kehle–Van de Moortel 2105.04604** [R: introduction] | Charged or massive field with slow decay. A new "oscillation condition" on the event horizon decides if the field stays bounded and the metric stays continuous. In both cases the field blows up in W^{1,1} | partial with SCC.md 1.3 to 1.5: the effect of oscillating horizon data is known in a related regime. **SCC.md does not cite it** |
| Luk–Oh–Shlapentokh-Rothman 2201.12294, Theorem 4.1 [R] | mass inflation reduces to "the field is not identically zero on the Cauchy horizon" | already used. Its proof of Theorem 7.8 contains the static alternative of our 1.6 |
| Costa–Girão–Natário–Silva 1707.08975 [R in part] | Λ > 0, exponential horizon decay e^{−sk₊v}: mass inflation if s is small, no mass inflation for large s. They write that for decay "slower than exponential", "mass inflation always occurs" (referring to earlier work with prescribed point-wise bounds) | partial: the exponential borderline is known as a heuristic and under point-wise bounds |
| Rossetti 2309.14420, 2506.08075 [A] | charged field and rough data with Λ | related |
| Ownby, Zenodo 23552350 (2026-10-22) [A] | the ingoing flux at the Cauchy horizon is the linear response to the horizon flux. The kernel decays at the rate k₊ | partial with the kernel argument in our proof; numerical, another matter model |
| Li, Zenodo 25084916 = hexagon 2612.01235 (known) | sharp Sobolev threshold in the same model | already in SCC.md or LIT.md |
| Cameron–Sbierski 2609.05167 [A]; Luk–Sbierski 2604.04877 [A] and Gurriaran 2603.17911 [T]; Shen–Song–Wan 2611.15318 [A] | inextendibility for s > 1; nonlinear Kerr interior; Vlasov | none for Theorem 1 |

- "Mass inflation is not monotone in the amplitude for oscillating data" (1.5): not found.

*Searches:* INSPIRE lists for 1702.05715 (6), 1702.05716 (1), gr-qc/0307013 (66), gr-qc/0309115 (34), 1704.05790 (5), 2001.11156 (15), 2105.04604 (7), 2201.12294 (4), 1501.04598 (15), 1512.08259 (1). arXiv: 7. Web: 1. Zenodo: 3. GitHub: 2. One request (1801.09695) returned no record.

---

# G. Topics of the running tasks

| topic | rating | details |
|---|---|---|
| G.1 Limit of the echoing sequence, 2 log(2+√3) | **partial** | see below |
| G.2 Computer-assisted proofs of echoing solutions | **large** for solution 1; none found for solutions 2 and up at D = 4 | see below |
| G.3 Penrose inequality, numerical counterexamples | **partial to large** | see below |
| G.4 Concentration criteria near critical collapse | **none found** | 3 arXiv queries, 1 GitHub query. The criteria themselves are classical |
| G.5 Convexity of √(v−y−r) | **none found** | 3 arXiv queries with "convex" and "area radius" or "scalar field", plus the queries in PRIOR_WORK_3.md |
| G.6 Non-self-similar singularities | **partial** | the vanishing-mass-ratio draft (D.2) is the main item. Singh 2210.11325 (approximately self-similar) and Kadar–Kehrberger 2602.03963 (exteriors of type II singularities, model equations) are related. "Modulated" or "type II" for Einstein–scalar: not found in 4 searches |

**G.1.** Repository nmoinvaz/choptuik-large-d, notes read on 2026-12-30:
- `EVEN_SPACING.md` (2026-12-28) [R]: the plateau on the past light cone of the higher solutions is identified with **Wyman's static scale-invariant solution IIa**. It has 1−2m² small on the cone, and at D = 4 the exponents −1 ± i√3. This anticipates the "plateau state" of LADDER.md.
- `STEP_FIXED_D.md` [R in part]: no formula for the step of the period was found. It says that the core is a slowly drifting self-similar solution, and that "the picture behind it changed in one point".
- `LADDER_LAW.md`, `PERIOD_ALL.md` [R in part]: fits and formal laws for the periods, for numbers up to 100 at D = ∞.
- **Not found:** the constant 2.6339…, the combination period×(1−mean), the role of the k² = 1/3 connecting solution, or any limit theorem. A code search for "2.633915" in the repository gave 0 hits. Global code searches for the digits gave only unrelated uses of arccosh 2.
- Solution 4 at exactly D = 4 is not in their table. They have solutions 1 and 3 there, and state on 2026-12-29 that solution 4 is solved down to D = 5. The rule "2n−1 growing modes" is theirs (PRIOR_WORK_3.md 5.1). They found five real rates for solution 3 at D = 4, with complex rates not searched.
- The repository changes every hour. Check it again before any announcement.
- Ecker–Ecker–Grumiller 2601.14358 [A]: an infinite family of echoing solutions in closed form at large D. The limit there is in the dimension and not in the solution number.

**G.2.** Solution 1: Reiterer–Trubowitz 1203.3766; Gonçalves Zenodo 25547669; Matuzas 25566023; Hernanz GitHub; Kuang issue 8444; Sun Zenodo 23645466 (map and spectrum); and Neko2333OWO Zenodo 24226610 (2026-11-14), "The exterior of the Choptuik spacetime and a characteristic completion": the exterior exists up to the future cone without trapped spheres [A]. D = 5: Gonçalves Zenodo 25582424. Solution 2: claimed only for D ≥ 10,002 and D = ∞ (Moinvaziri). **A proof of solution 2 at D = 4 was not found.** Tools: Glogić–Hilditch–Wallauch 2512.16623 (echoing blowup for a wave-maps type equation), and GitHub matthieucadiot/NLW_Supercritial.jl (computer-assisted echoing solution of a quintic wave equation, 2026-10).

**G.3.**

| item | content |
|---|---|
| **Jaramillo–Vasset–Ansorg 0712.1741 (2007)** [R in part] | numerical test of Penrose-type inequalities, with angular momentum, in axisymmetric data with one or several marginal surfaces and two free functions q and ω. The preliminary results support the inequality. It includes a case with a second horizon. This is the method of our `penrose/` folder |
| "Dain et al. 2002" [as cited in 0712.1741, not opened] | source of the free functions and of the strengthened inequality |
| Khuri–Sokolowsky–Weinstein 1902.00501 [A] | proof of a lower mass bound with area, J, and charge, axisymmetric maximal data, under extra assumptions |
| **Xu 2512.06918** (v4) and Zenodo 17848627 [A] | claims a proof with angular momentum for axisymmetric vacuum data with a stable marginal surface. If correct, a search in axisymmetry within its hypotheses cannot find a counterexample |
| **Physics Commons 8757 and 12543** (2026-12) [R: statement] | claims smooth vacuum counterexamples **without axisymmetry**, for every angular momentum that is defined on the horizon only |
| **hexagon 2612.05468** (Tanaka, 2026-12-21) [A] | claims axisymmetric vacuum data where the outermost *future* marginal surface has area more than 1.05·16πm². It makes no claim on the minimal-area form |
| Hirsch–Wang 2604.26046; Bray–Dolmen–Khuri–Schmidt 2610.20559; Howe–Huffman Zenodo 24322453; Hirsch–Huang 2510.10306 [the last one as described in issue 8757; the others A] | counterexample to a variant; proof for a large class of data; proof candidate for mixed horizons; Kerr is not a mass minimizer |

- **Advice:** state precisely which form is tested: minimal enclosing area or apparent horizon, axisymmetry or not, and which J. Two forms already have claimed counterexamples, and one has a claimed proof.
- A search with linear momentum in the bound (our `momentum.py`): one arXiv query and one web search, nothing found.

*Searches for G:* arXiv 20 queries. Web 4. GitHub 9 code queries in the repository, 3 global number queries, 8 repository or issue queries, 17 notes opened. Zenodo 4. Hexagon 2.

---

# H. What to do

1. Do not announce or start "instability of the vacuum cones" as a first result. Read Zhou's Sections 2 to 5 and 14 to 16 first. The parts that I did not find elsewhere are: almost-sure and shy versions, seeds without a source in the band, sharp exponents, and perturbed interiors.
2. Question 1 (a smooth vacuum example) is open, and I found nobody with a claim. The published obstruction is specific: inside the κ-self-similar class one needs κ ≥ 1/4 for a C² metric. The only step seen in this range is the family of cone data in Physics Commons 11840, Theorem 2.
3. Rewrite the novelty section of SCC.md with Luk–Oh 1501.04598 and Kehle–Van de Moortel 2105.04604.
4. Cite the October 30 draft next to An–Chen–He.
5. Compare the journal version of Li–Liu with arXiv v2 before any statement about its hypothesis.
6. Before each new task, search these channels too, because items here were missing from the arXiv: Physics Commons issues, Hexagon, Zenodo, GitHub repositories, and authors' home pages.

# I. Limits of this sweep

1. Semantic Scholar refused most calls. INSPIRE and OpenAlex replaced it.
2. INSPIRE has no record or no citation data for Zenodo, GitHub, Hexagon, and Physics Commons items.
3. Zhou's paper has 471 pages; I read the introduction, the scope section, and most of the errata. The other two AI texts were read only in their summaries and theorem statements.
4. The journal versions of Li–Liu and of the 2002 Penrose paper were not opened. Singh's thesis was not opened. The vanishing-mass-ratio draft was seen only as quoted.
5. arXiv keyword queries search abstracts only. A lemma inside a long paper can be missed.
6. alphaXiv has no usable query interface that I know of. I used one web search for its December 2026 posts, and no new relevant one appeared.
7. Search counts are approximate to about 10 %.

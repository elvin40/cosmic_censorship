# Referee report: Zenodo 25547669, Zenodo 23645466, and our planned computer-assisted proof

Date: 2026-12-29. One referee. I read the texts and parts of the code. I did not run any downloaded code.
Labels: [read] = I read the main theorem and the relevant sections. [abstract] = record text or abstract only. [mine] = my own calculation or argument, with no second reader.

## 1. Answers

1.1 **Zenodo 25547669 (Gonçalves): CREDIBLE PROOF, not refereed by a human expert.** I found no step that fails. Section 3.4 lists what I did not verify.

1.2 **Zenodo 23645466 (Sun): NOT A PROOF.** It is a careful numerical paper, and it does not claim a proof.

1.3 **Our plan is not new.** Three other works matter more than the two records. All three appeared between 2026-12-21 and 2026-12-26. They count the multipliers of the half-echo map itself and claim the nonlinear threshold theorem (Section 4). The project files mention the authors Hernanz and Matuzas only by name. LIT.md lists the third work [A], but not its mode count.

1.4 **Recommendation: do not proceed** with the computer-assisted proof of the growing mode.

## 2. Notation

- Δ = 3.445452... is the echo period and H = Δ/2 = 1.722726 is the half echo. Gonçalves writes K for H, Hernanz and the GitHub work use other letters.
- h = ∂_r(rφ) is the data function on an outgoing light cone. φ is the scalar field.
- P is the half-echo map: linear evolution over H, rescaling of lengths by e^H, and φ → −φ.
- A multiplier is an eigenvalue of P. Its rate is λ = log(multiplier)/H.
- s is the exponent of Gonçalves, with λ = 2πs/K.
- μ = 0.168307... is the null rescaling constant of Reiterer and Trubowitz (RT, arXiv:1203.3766).
- The essential spectral radius is the largest modulus in the part of the spectrum that does not consist of isolated eigenvalues of finite multiplicity.

## 3. Zenodo 25547669

### 3.1 Record

- Author: Edivaldo Amaral Gonçalves, Instituto Federal de Mato Grosso, Brazil. Single author.
- Version 1: 2026-10-09 (Zenodo 23251930). Version 2: 2026-10-09 (23270506). Version 3: 2026-12-22 (25547669). The Portuguese PDF is a translation.
- Code and certificates: github.com/edivaldo-amaral/choptuik-espectro. Large data, 16 GiB: Zenodo 23222363 (not downloaded).
- AI systems wrote most of the code, the derivations, and the manuscript. The author states this and gives a dated account.
- The paper states: "the mathematical arguments and computational certificates have not undergone independent expert review."

### 3.2 Statement, quoted

"**Main Theorem.** Let (ḡ, φ̄) be the Choptuik spacetime of [34]. Consider spherically symmetric linear perturbations of Floquet type, with L realized in Y+ or, equivalently in the region considered, in the torus space (Section 2.6); physical modes in the regularity class of Definition 4.1, smooth in τ and real analytic in ξ up to and across the light cone; and gauge transformations as in Definition 4.2.

(1) Roots of L. Modulo (i/2)Z, the roots of L in the half plane Re s > 0, counted with algebraic multiplicity, are exactly four. Each of them is algebraically simple and has a real representative: [table] On the imaginary axis, the only root of L is s ≡ 0; it is algebraically simple, with eigenvector ∂_τ ω̄, the infinitesimal translation of the phase.

(2) Physical modes. The space of physical Floquet modes with Re s > 0, modulo gauge, is one-dimensional: it consists of the modes with exponent s∗, and there are no generalized modes (Jordan chains) of length ≥ 2. If the past light cone of the singularity is held fixed (Definition 4.3), the quotient by the smaller group of cone-preserving gauge transformations is two-dimensional: the additional class has exponent µ and is tangent to the one-parameter family of exact solutions obtained by translating the singular point, all of which are isometric to (ḡ, φ̄). It is therefore not a second instability of the critical solution, but the effect of fixing the time of the singularity."

The table of the four roots:

| root | enclosure | eigenvector |
|---|---|---|
| s = μ | 0.168307078963... | pure gauge |
| s_B | 0.0414194105 ± 3.7·10⁻⁵ | violates the constraints |
| s_K | 0.401024733 ± 1.72·10⁻⁴ | violates the constraints |
| s∗ | [0.73316949, 0.73318983] | satisfies the constraints; physical |

So λ ∈ [2.674040, 2.674115] and 1/λ ∈ [0.373955, 0.373966].

| question | answer |
|---|---|
| Background | The solution of RT. Existence and error bounds are imported from RT as stated. No new existence proof |
| Function space | Weighted ℓ¹ and ℓ² spaces of Fourier–Chebyshev coefficients. The modes are analytic in the radial variable across the past light cone |
| Operator | L(s) = L(0) + s, the linearization of the RT evolution system in periodic coordinates. It is not the half-echo map P. The half echo is used only to split the problem into two sectors |
| Time translation | Treated: it is the gauge root s = μ |
| Phase translation | Treated: root s = 0, simple |
| Field shift and global scaling | Not visible to L. Part (2) makes no claim on the imaginary axis (Remark 3.3) |
| Evolution | Excluded: "It asserts nothing about the linearized evolution semigroup, nor about the nonlinear dynamics" (Remark 3.2) |

Correction to PRIOR_WORK_2.md line 19: only Sun uses the half-echo map as an operator.

### 3.3 Method

- **Background.** The data files of RT are used as exact dyadic numbers. The RT bounds are 2⁻²⁷⁷ for the final data and 2⁻²⁵ for the correction that the certificates neglect. The spectral estimates are not a second enclosure of the background.
- **Large real part.** A bound on the numerical range gives no roots for Re s > 2.9261. It uses a 7 × 7 symbol on 2048 × 4096 grid points in ball arithmetic (Arb), plus exact Lipschitz constants.
- **Count.** An operator form of Rouché's theorem (Gohberg–Sigal) compares L with a block-diagonal reference on 174 discs along the contour. The finite block has dimension 14016. The rest is 26 finite blocks and a far part with closed-form bounds. The criterion is θ < 1, where θ is the spectral radius of a 3 × 3 matrix of norm bounds. The largest θ is 0.99910.
- **Gauge roots.** A rank-two perturbation moves the roots 0 and μ away from the contour.
- **Location.** A Newton–Kantorovich argument encloses each root and proves that it is simple.
- **Constraints.** The identity K(s)C(s) = M(s)L(s) and the injectivity of K at s∗ prove that the physical mode satisfies the constraints exactly.
- **Rounding.** The text describes three levels: exact rational arithmetic, Arb, and a posteriori bounds on double-precision linear algebra (standard γ_n bounds and Rump's test for positive definiteness). The code that I read (verified_norms.py, rouche_L_rig.py, certify_symbol_numerical_range.py) agrees with this description.

### 3.4 Soundness

**Checks that I made [mine].**
- The four lines of the Newton–Kantorovich table satisfy the three stated inequalities with the printed numbers. I used exact rational arithmetic.
- The stored discs cover the boundaries of both contour rectangles. I used my own floating-point test.
- The stored 3 × 3 matrices give spectral radii at most 0.99841 and 0.99907. They are 2 to 3·10⁻⁵ below the stored θ, because the correction of version 3 did not update these diagnostic matrices. The conclusion θ < 1 does not change.
- I recomputed the bound ‖G‖ < 5.47·10⁻⁸⁰ in Lemma A.1. It is correct.
- I followed the gauge argument (Lemma 4.5) and the resonance argument (Lemma 4.9, R1 and R2). I found no error.
- exp(2πs∗) = 100.1535 agrees with our measured 99.8 to 100.05, with Sun, and with the three works in Section 4.
- References: seven entries exist with the correct data (RT, Gohberg–Sigal, Rump, Gómez-Serrano, Chen–Hou, Martín-García–Gundlach 1999, and Reiterer 2015). The quotation from RT on perturbations is verbatim.

**Steps not fully proved in the text, or not verified.**
1. The theorem depends on the RT existence proof. The project notes say that two RT files (EXTERIOR_ESTIMATE) are not public, so the audit of RT is "partial". Three later works give independent existence proofs with the same H, which lowers this risk.
2. Lemmas 2.6 and 4.8 (independence of the function space) are called "sketch". Appendix A.5 gives the argument. Some closed-form constants are only in the code.
3. Lemma 5.3 (numerical range) is a computation. The paper says that no one recomputed it independently.
4. Section 5.3 describes how the bounds extend from a contour point to a disc. The full formulas are only in the code (rouche_L_disco.py).
5. Version 3 says that all affected certificates "were regenerated". The correction log is more precise: the two costly stages were not recomputed. A script added upper bounds for the change to the stored numbers. This is legitimate if the script is correct. I did not check the script.
6. The standard verification program (level 1, two hours) reads several bounds as stored values. Full recomputation takes days, and the author repeated only samples of it.
7. Double-precision bounds assume a conventional matrix product in the linear algebra library. The paper does not discuss fast matrix algorithms.
8. The margin is small: 1 − θ = 9·10⁻⁴ at the worst disc. The error in version 2 used 2.5·10⁻⁵ of this margin.

**Signs of unverified machine text.** I found none of the usual ones: the constants are stated, the numbers are consistent, and the references exist. The project notes record refuted attempts and corrected errors.

**Verdict: CREDIBLE PROOF.** This verdict comes from reading. It is not a certification of the code.

## 4. Other claims of the same theorem or a stronger one

This is the decisive part. The arXiv search (nine queries) gave no such paper. The claims are on Zenodo and GitHub. None is refereed. All were produced mainly by AI systems, as their authors state.

| work | date | operator and class | count | beyond the count |
|---|---|---|---|---|
| Hernanz, github.com/marcoshernanz/critical-collapse, paper.pdf [read: Sections 1, 6.2 (end), and 7] | 2026-12-21 | Half-period map on outgoing cones; analytic data on an ellipse | Exactly 3 multipliers with modulus above 3/5: 1, e^T, and μ₁ ∈ [100.1487, 100.1582], where T is his half period. The variables remove the field shift | Own existence proof. The threshold is an analytic hypersurface. Scaling law at the departure |
| Matuzas, Zenodo 25566023 [read: Sections 1, 2.2, 3.2 to 4.2, 11, Appendices B.5 and E] | 2026-12-23 | The map P on h, on analytic functions near [0, r_C] (r_C = radius of the past light cone) | Exactly 4 multipliers with modulus at least 0.7: m, e^H, 1, −1, all simple; m = 100.153465564052194747545 ± 1.3·10⁻¹⁴ | Own existence proof. Threshold hypersurface. Mass law on a fixed ray and curvature law |
| Matuzas, Zenodo 25605047 [read: introduction and Theorem 1] | 2026-12-24 | As above | Uses the first paper | The law for a Gaussian and three other explicit pulses, with an explicit neighborhood of size about 10⁻⁸ |
| Kuang, github.com/OpenRSI-Foundation/physics-commons issue 8444 [read: theorem statements, Section 4, list of limits] | 2026-12-26 | Linearized half-echo map on C^k([0, x_b]), k ≥ 2; x_b is just outside the past light cone | Exactly 4 multipliers with modulus above 1/2: −λ₁, −e^H, −1, 1 (no sign change in the map); λ₁ = 100.153465564052194747545 ± 3·10⁻²³ | Threshold hypersurface in C^k, k ≥ 3. Dispersal, black holes, and threshold naked singularities for asymptotically flat data. "no human has read it" |
| Gonçalves, Zenodo 24845615 [abstract] | 2026-12-04 | Nonspherical polar perturbations with angular degree 2 | No growing or neutral mode, conditional on stated assumptions | — |
| Tunguz, Zenodo 25686155 [abstract] | 2026-12-27 | One family of Cauchy data | "under hypotheses H1–H4" | Bounds on the final Bondi mass |

Notes.
- The values of m agree in all digits given by Matuzas and Kuang.
- Hernanz and Matuzas describe rounding control and publish code. I did not audit these works to the level of Section 3. I give no verdict on them.
- Two more relevant records were not opened: the alphaXiv page of a December 2026 article on scalar-field collapse (access refused) and the full Tunguz paper.

## 5. Zenodo 23645466

- Author: Xulei Sun, Yale University. Date on the PDF: 2026-10-06. Record: 2026-10-25. An earlier record with the same title exists (23197629, 2026-10-06). Code: github.com/feixukeji/choptuik-fixed-point-floquet.
- **There is no theorem to quote.** The central statement is: "among spherical perturbations smooth across the horizon, symmetry modes aside, one mode grows, and the slowest decaying one, not previously reported, has λ1 = −0.895 ± 0.010."
- **Background.** Computed by a Newton–Krylov iteration as a fixed point of the numerical half-period map. RT is used only for comparison.
- **Operator.** The derivative of the numerical half-period map in Bondi-type variables. This is the same construction as our P, up to the sign.
- **Symmetries.** Treated in closed form: field shift (+1), phase (−1), and time origin (−e^{Δ/2}). With the sign change these are −1, 1, and e^H.
- **Spectrum.** Eigenvalues of finite matrices at several resolutions. There is no tail bound and no enclosure. The author says that the raw matrices have 10, 16, and 30 exponents with positive real part and that "The count is therefore a statement about the modes that survive the controls". The outflow threshold is "not a proved infimum".
- **Error bars.** They describe scatter between runs. They are not bounds. There is no interval arithmetic.
- References: I checked four entries (Choptuik 1993, Garfinkle 1995, Martín-García–Gundlach 1999, RT). They exist.
- **Verdict: NOT A PROOF.** Good numerical evidence. The horizon exponent 0.6138552 agrees with 2πμ/K = 0.6138553, which I recomputed from RT.

## 6. Overlap with our plan

6.1 **Our plan.** REVIEW_CONE.md 6.2: on L², modulo time translation, the smallest singular value of P − z on abs(z) = 50 is 21.5. So an operator error below 21 keeps exactly one real multiplier above 50 (rate above 2.27). It needs an enclosure of the background and of the linear evolution. CONE_SEARCH.md: a quadratic cone, invariant under P, with a budget of about 1.

6.2 **Comparison.**

| item of our plan | status |
|---|---|
| Enclosure of the background in Bondi-type variables | Done in Matuzas (Theorem 20) and Kuang (Theorem 1). Hernanz has it in related double-null variables |
| Enclosure of the linear evolution over a half echo | Done in all three |
| Homotopy with resolvent bounds on a circle | Same method in Matuzas (Appendix B.5) and Hernanz (Section 6) |
| One real simple multiplier above 50 modulo translation | Weaker than their results: they exclude all others down to modulus 0.7, 0.6, and 0.5 |
| Rate bound | Ours: above 2.27. Theirs: many digits |
| Statement on L² instead of analytic or C^k functions | Not stated there, but it follows by 6.3 |
| Consequence for the evolution, not only for modes | Gonçalves does not have it. The other three do |
| Explicit invariant cone; explicit set {‖f‖ ≤ C·V_f(0.45 r_C)} of growing linear data | Not found in any of these works |
| No invariant one-sided cone, because of φ → −φ | Not found in any of these works. It is a hand proof and needs no computer-assisted step |

6.3 **The L² statement is a corollary [mine].** Let A be the space of analytic functions of Matuzas, on thin neighborhoods of [0, 1].
- A is dense in L²(0,1), and P is compact on A.
- On L² the essential spectral radius of P is 3.3 (REVIEW_CONE.md 2.6, one hand proof).
- For large abs(z) the resolvents on A and on L² agree on A. By analytic continuation they agree for abs(z) > 3.3, away from the eigenvalues. So the spectral projections agree on A.
- The projections have finite rank and A is dense. So the eigenvalues with modulus above 3.3 and their multiplicities are the same on both spaces.
- Result: if the theorem of Matuzas is correct, P on L² has exactly two multipliers with modulus above 3.3: m and e^H. Modulo translation only m remains.
- Kuang uses the same argument for C^k (Lemma 4.2). For bounded functions I recomputed the factor from our data as 1.942. His Lemma 4.1 gives e^{H − 2πμ} = 1.945. The two agree.
- So this statement needs no new computation. Its proof has one paragraph.

6.4 **Would our computer-assisted proof be new?**
- As a mode count or a rate bound: no. It would be a fifth proof of a weaker statement, if the four existing ones are correct.
- As an independent confirmation: it has some value, because no human expert has checked the others. It is not a new theorem.
- As an explicit open set of growing data in the linear theory: yes, as far as I found. This statement needs the budget of 0.6 to 0.8 %, not the resolvent budget. The set depends on the slice and on the norm. The nonlinear theorems already give the more useful fact: the growing data are the complement of a hypersurface.

6.5 **What remains open according to these texts.**
- Nonspherical perturbations: polar degree 2 only under assumptions; axial modes and other degrees have no rigorous result (Gonçalves, Section 8.3).
- Data less regular than C². Hernanz computes formally that data with φ in C^{1,k}, k < 0.629, are unstable, and says that the number of unstable directions depends on the class. My value from our background is 0.628.
- Local uniqueness in the formulation of RT (they do not state it formally). Matuzas and Hernanz prove local uniqueness of their fixed points.

I did not test whether these are good targets. They are not recommendations.

## 7. Recommendation

7.1 **Do not proceed** with the computer-assisted proof of the growing mode, by the resolvent route or by the cone.

7.2 If a later argument of the project needs the mode, cite Gonçalves, Hernanz, Matuzas, and Kuang as unrefereed. State the needed fact as an explicit hypothesis, for example: "P has exactly one multiplier with modulus above 50 modulo time translation". An audit of the code of Matuzas or Hernanz costs less than a new proof. Hernanz reports about 9 processor hours for a full run, and Matuzas reports 30 to 100 minutes.

7.3 LIT.md and PRIOR_WORK_2.md need the entries of Section 4. I did not change them.

7.4 The field moves in days. Repeat this search before any new step on the threshold solution.

## 8. Not checked

- No downloaded program was run. The 16 GiB data set was not opened.
- Of about 25,000 lines of Python in the Gonçalves repository, I read five files in full or in large part.
- I read the Hernanz, Matuzas, and Kuang proofs only in the sections listed in Section 4.
- 6.3 and the hand checks in 3.4 have no second reader.
- The Zenodo search covered five queries with 25 records each. The search engine is loose, so other claims may exist.
- All downloaded files were deleted.

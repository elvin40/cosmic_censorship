# Referee report on GROWTH_A.md (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One referee, one session. The reviewed files were not changed. Scripts and logs: `review_growth_a/`.
Verdict words: *holds as written*, *holds after repair*, *fails at a named line*, *not checked*. "Holds" always means: the proof is correct if the inputs listed for it are correct.
"EE" = EXIT_ECHO.md, "C99" = Christodoulou, Annals 1999 (local PDF, Sections 1 to 4 read for this report). The referee is the same kind of author as the writer. This is weaker evidence than a reading by a human specialist.

## 0. Verdicts

| no. | item | verdict |
|---|---|---|
| 1 | Lemma 1 (smallness on one cone) | **holds as written** |
| 2 | Theorem 1 (quiet phases have bounded length) | **holds after repair** (small: one wrong formula, two missing inputs, order of choices in step 3; Section 2) |
| 3 | Theorem 2 (linear blueshift, universal m₀ > 0) | **holds as written**, given Theorem 1 |
| 4 | Theorem 4 (one explicit direction) | **holds after repair** of the quotation of C99 Theorem 3.1. The stated range of p is correct but too small by a factor 2 |
| 5 | Theorem 3 (censorship in the closure of smooth data in C^{0,β}, W^{1,q}) | **holds as written**, given its inputs. One necessary input (Theorem 18) was *not checked* (Section 5.6) |
| 6 | Proposition 1 (spectrum at K = 1/3) | **holds after repair**: the rates are right, but each rate −4n/3 has algebraic multiplicity 2, not 1 |
| 7 | Theorem 5 (counterexample) and 6.4 | **holds as written**. The repair of Proposition 1 does not affect it |
| 8 | Section 7 (smooth case is open) | **holds as written** as an analysis |

**I found no failing line that stops a theorem.** Smooth weak censorship is not proved by this file, and the file says so.

## 1. Lemma 1

Checked line by line.
- θ = r^{−1}∫₀^r w is correct, because (rθ)_r = w. So abs(θ) ≤ 𝓔, μ ≤ 𝓔², a ≤ 2𝓔².
- I derived EE (3.1) again from (2.1) there: dw/d log r = (1−2a)w − (1+a)θ³ + 3aθ. Correct, and abs(𝒮) ≤ 8𝓔³.
- Decay: after the factor e^{(t−t₀)/2}, the kernel is at most e^{−(½−δ)Δ}, Δ = fall of log r ≥ t−t′. The inequality G ≤ 𝓔(t₀)+CG³ and continuity of 𝓔 close the estimate. The size of W does not enter.
- r^{−1/2}w: abs(θ) ≤ (2/3)r^{1/2}M, so the source is at most C𝓔²M. Correct.
- End: the total variation of h on the late cone is at most 4M(t₀)r_C^{1/2}. After subtraction of a constant the extended datum has compact support and small variation.
- *Remark to add.* The 1993 theorem gives a regular solution of bounded variation. "O is not singular" for smooth data also uses that smoothness persists while the solution is regular in this sense. This is standard, and it is not stated.

## 2. Theorem 1

Negation of the statement: ω₁ = 1/n, L = n. T(data) is the fixed time t₂ of DRIFT.md Theorem 1. This is the correct order of quantifiers.

2.1 *Step 1.* Holds.

2.2 *Step 2, universal constants of DRIFT.md Theorem 1.* I derived that theorem again. It holds as written.
- (3.1) there gives abs(σ(t′)) ≤ ρ(t′)e^{−3cτ/4}. So the regions are closed under backward rays, down to the first cone.
- The weighted propagator is exp(τ−Δb−mcτ+e′τ), abs(e′) ≤ 1, and −Δb = ∫(a_C−1) ≤ (A−1)τ. So it is at most exp((A+1−mc)τ) ≤ e^{−τ} for mc ≥ A+3. The width d depends on (c,m,A) and the constants of the 1991 criterion only.
- The interpolation on an interval of length ρ costs only (1+D)^{1/2}. The factor ρ(1+D)^C is bounded.
- The data enter only through z(t₀)e^{−(t−t₀)/2}. So d and B are universal, and only t₂ depends on the data. A is universal by NOLIMIT.md 3.1, which I also derived again (all five steps, A₀ < 35).
- The only cited input is the trapping criterion of 1991, as quoted in C99, p. 192. Its use for two spheres with v < V is correct. WCC.md 3.2 gives a direct proof of the same criterion.

2.3 *Step 3.* **Holds after repair.**
- The formula "φ_C′ = −θ_C − ζ_C up to sign" is wrong. From h′ = a_Cθ_C, θ_C′ = a_Cθ_C + ζ_C, and φ = h − θ: **φ_C′ = −ζ_C**. This makes the step easier. No other line changes.
- "∫ζ_C² → 0" gives ∫abs(ζ_C) → 0 only on windows of *bounded* length. On a window of length √n the Cauchy–Schwarz bound is only O(1). So the text must first fix η, prove q → 0 on r ≥ ηr_C, and then choose η_n → 0 by a diagonal argument. The phrase "choose η_n → 0 slowly" permits this. It should say it.
- ∫_σ^0θ² ≤ log(1+a_C)+∫a → 0 for fixed η, so φ − φ_C → 0. W−1 ≥ e^{abs(σ)/2}−1 for a ≤ ½, so ℓ(η) is finite and universal. Correct.

2.4 *Step 4 (EE Theorem 1 with a moving start time).* **Holds.** This was the main question.
- EE Theorem 1 is stated for "all late u". What its proof uses is: q < ε for η r_C ≤ r ≤ R on the window that the selection visits, for each fixed η > 0 and n large. Step 3 gives this on J_n′.
- *Selection.* The radii double, so the displacement is at most CK_n η_n^{1−ε}r_C, in the time normalized by ν = 1 at R = r_C/2. The change of normalization between R and C is 1+o(1), because ∫a dσ → 0 there. If K_n → ∞ with K_nη_n^{1−ε} → 0, the displacement is o(1) in t. This includes the last window of length K_nρ_*^{1−ε}R^ε. So everything stays in J_n′ if the start is at s_n+√n+1. R must be held fixed during one selection. This is harmless, since r_C changes by o(r_C).
- *Rescaled domain.* It contains r ≤ R/ρ_* ≥ 1/(2η_n) → ∞, and a time depth cK_n → ∞. So the limit exists for all u ≤ 0 and r > 0.
- *Steps 3 to 7 of EE.* I went through them again: the weighted estimate at r ≥ 2, finite mass, the second limit backward in time, D ≤ (½+C/r)D from r = ∞, and the static solution with 0 ≤ a ≤ A. All are correct, and none uses a constant of the data.
- *Missing input.* The equicontinuity of φ in time at r > 0 needs the outflow law NOLIMIT.md 3.2 (bound for ∫ζ²). EE and GROWTH_A name only 3.1. NOLIMIT.md 3.2 has a short proof from 3.1, so nothing is lost. Add it to the list.

2.5 *Step 5.* Holds, with ε < ε₀.

2.6 *Repaired or unrepaired statements?* REVIEW_EXIT.md asks for repairs of EE (2.5), of (U₊), and of the words "C¹ data" and the Hölder version in EXIT_SMALL.md. GROWTH_A uses none of these in a proof. It uses EE Theorem 1, EE Lemma 2.1, and the Addendum in 2.4. REVIEW_EXIT.md accepts all three. (U₊) appears only in a remark (7.3), and there the repaired form must be meant. Remark 3.3 agrees with the repaired reading of "C¹".

## 3. Theorem 2

Holds as written. Step 1 uses a_C ≤ A twice, and A is universal. Step 2: the intervals [s_i−δ₀,s_i+L] are disjoint, and the cover is correct. Step 3: D is Lipschitz, and D′ = 0 almost everywhere on {D = 0}. The final constant depends on ω₁, L, A only. The data enter only in the additive constant.
- m₀ is positive and universal. It is not explicit, because Theorem 1 uses compactness. With the proved size of A (larger than e^{30}) any explicit version of this proof would give an extremely small number.
- Consistent with the examples: rough k-family (excluded, since not smooth), K = 1/3 (γ/t → 1/3), threshold solution (0.386).
- m₀ ≤ 1/3 is correct, and it uses Theorem 5.

## 4. Theorem 4

4.1 **Quotation error.** C99, p. 214, defines h(s) as the *square root* of the mean square. GROWTH_A 2.1 and 5.1 say "mean square". So the hypothesis of C99 Theorem 3.1 is limsup h̃/g = ∞ with h̃ ≥ c·abs(λ)·s^p, not c·λ²s^{2p}.
- Correct line: log(s^p/g(s)) = γ/4 − p(t+5γ) ≥ γ(¼ − 5p − p/m).
- So the theorem holds for the larger range **0 < p < m₀/(4(1+5m₀))**. The proof in the file asks for more than necessary, so its statement is true.
- The same correction applies to 2.1 ("mean square exactly at g" describes C99's example f₂ correctly, but there h/g = g^{−1/2} → ∞).

4.2 **Coordinates.** s = log(r/r_C) on the first cone, r = v/2 there, so v−V = V(e^s−1), and ϑ = r∂_rφ = 2f. The new part of e^sϑ − ϑ(0) is 2λV^ps^p(1+O(s)), and the part of f is O(s). Correct, since p < 1. γ and I are the same functions, up to additive constants. The time t = 0 is the first cone in both texts.

4.3 **Hypotheses of C99.** γ unbounded: Theorem 2. I → ϑ(0): otherwise C99 Theorem 2.1 gives an apparent horizon that issues from O, against f ∈ P_R. Bounded variation: (v−V)₊^p is monotone near V. Correct. No preprint is used, as claimed.

4.4 The consequence (approximation in C^{0,β}, β < p₀) is correct: for β < p the function (v−V)₊^pχ is in the closure of smooth functions in C^{0,β}, and in X.

## 5. Theorem 3

5.1 **The space.** Y_β = X ∩ (closure of smooth functions in C^{0,β}_loc), with the joint topology, is a complete metric space: X is a Banach space, the second factor is a Fréchet space, and both embed continuously in the continuous functions. The same holds for X ∩ W^{1,q}_loc. So Baire's theorem applies.

5.2 **Closed set.** The complement of P_R is open. Direct check, from Cauchy stability only: if V(f) > R, a regular triangle persists. If f has a sphere with ∂_vr ≤ 0 on a cone u₀ < V(f), then ∂_vr < 0 on a slightly later cone u₁ < V(f), because ∂_u(r∂_vr) < 0. This is a strict inequality in a compact regular region, so it persists. A solution with ∂_vr > 0 cannot break down at r > 0. So "the trapped set is open" is true in X, hence in every finer topology. This agrees with SYNTHESIS.md Lemma 2.

5.3 **Density.**
- *Smooth data are dense in Y_β.* The cut-off at v = 0 converges in both norms: ∫abs(f)/v < ∞ gives the X part. For the Hölder part, f(0) = 0 and the closure property give abs(f(v)) = o(v^β). For W^{1,q} use Hardy's inequality. Mollification after the cut-off is standard.
- *The perturbed datum stays in the class.* f and the bump are smooth, so f + c₀h^β(…) is smooth. Its C^{0,β} size is Cc₀, uniformly in h, and its W^{1,q} size is also Cc₀.
- The argument is by contradiction inside a ball, so it is not necessary that one fixed datum is a limit of good data. Emptiness of the interior of P_R plus closedness gives nowhere dense. Correct.

5.4 **Step 3, the comparison of two exteriors.** I did not open the text of Theorem 12. I derived the statement that is needed from WCC.md 3.3, with (H3) replaced by the running maximum M(t) = max_{s≤t}b(s):
- Take v = c·e^{−M(t)}t^{−N₁}. Then σ ≤ ct^{−N₁} along the ray at all earlier times, so the integral of σlog(1/σ) over [0,t] is small, without a blueshift gap. The error terms in WCC.md 3.3, Steps 4 and 5, are at most Ct²·t^{−N₁}log t. So they close.
- The end step gives F(v) ≤ C(log(1/σ))^{1/2}e^{−γ(t)} ≤ Ct^{1/2}e^{−γ(t)}.
- With F(2h) ≥ ch^β this is γ(t) ≤ βM(t) + C log(2+t). This is the inequality used in step 3.
So step 3 does not depend only on Theorem 12. h → 0 along this choice also if b is bounded, because of the factor t^{−N₁}.

5.5 **Step 4** is correct: mt − C ≤ β(1−m)t + C log t is false for large t if β < m/(1−m).

5.6 **Step 5.** Residual set: correct, given SYNTHESIS.md Lemma 1. *Not checked:* Theorems 14.2, 18, and 20.4 of the other body. Their files are outside my permitted scope. 14.2 and 20.4 can be replaced by 5.2 above and the Cauchy stability of arXiv:2612.33501 (accepted as given). Theorem 18, "not in P ⇒ null infinity is complete" for data with this regularity, is needed for the last sentence of Theorem 3, and it has no replacement here. Without it the conclusion is: the untrapped singular data are meager.

5.7 **Is the statement empty if m₀ is not explicit?** No. m₀ > 0 is a proved universal number, so the interval (0, m₀/(1−m₀)) is not empty. The theorem says: *there is a universal β₀ > 0 such that the statement holds for all 0 < β < β₀.* I recommend this wording. No single value of β can be named. β₀ ≤ 1/2 for this method.

5.8 **What the class means.** The good data are residual in a space that contains rough data. The theorem does not say that one smooth datum can be corrected by a smooth change. It does not contradict Zheng (2605.16235): smooth functions are not dense in his full Hölder class.

5.9 **A shorter proof for small β.** For β < m₀/(4(1+5m₀)), Theorem 4 with 5.2 gives "meager" from Theorem 2, C99, and Cauchy stability only. I recommend this as the main text.

## 6. Proposition 1 and Theorem 5

6.1 **Independent computation** (`spectrum_k13.py`). Exact background in the variable y = R/abs(η₀) on the cone: φ = (√3/2)log(1−y), θ = −√3y/(2−3y), r = y(1−y)^{1/2}, past cone y = 1/2. I linearized the Bondi flow EE (2.2) in my own discretization, with 60-digit arithmetic. The environment `pairing/.venv` has no mpmath, so I ran it with `feedback/.venv`.
- Background residual 1e−17 at N = 40; k² = 0.333333333333; a at the past cone = 0.333333.
- Eigenvalues at N = 40, domain up to the cone: 1.0 (to 60 digits), 0 (1e−35), −1.33333333 ± 1.0e−5 i, −2.66666 ± 0.0012 i, −3.992 ± 0.054 i.
- Domain slightly larger than the cone: 1.0, 0, −1.33332113 and −1.33334554, −2.66667 ± 0.0003 i, −4.0001 ± 0.006 i.
- So the rates 1, 0, −4/3, −8/3, −4 are confirmed. NUMERICAL, no error bounds.

6.2 **Repair.** Each negative rate appears as a *pair* that converges to one point, with a square-root splitting. This is a Jordan block of size 2. *Proof.* The coefficient of the singular part at z = 1 is a multiple of 1/Γ(−d′/2)². At d′ = 2n′ this has a **double** zero. So the derivative in d′ of abs(η)^{d′}F is also smooth across C and solves (6.1). The first one is 𝒰 = log abs(η), which solves (6.1) by inspection (`jordan.py` checks the first two). These solutions are of the form T·e^{−4nT/3}(…).
- The sentence "There is no other one" is true for pure modes e^{ΛT}ψ(x). It is false for generalized eigenvectors. Theorem 5 (iii) and the Addendum need the full spectral subspace. All of these solutions decay, so only "ν ≤ 4/3" must be read as "ν < 4/3".
- The eigenvalues 1 and 0 are simple.

6.3 **The other steps of the proof.** The equation (6.1), the degree count d′ = d−2, regularity at the center, the integer cases of ρ, and the case 𝒰 = 0 are correct. The action for ℛ is quoted from memory by the author. 6.1 confirms its consequence by a method that does not use it.

6.4 **Theorem 5.** e = 1/2 < k−2 for k ≥ 3. (B1) and (B2) hold: κ = 1/3, and rays inside R = −η reach R = 0 before O. By EE Lemma 2.1 all spectrum with abs(z) ≥ 1 comes from smooth modes, so it is {constants, shift}. The Addendum compares each state with one smooth background, so no derivative is lost. The smooth datum exists: take a cone of the state slightly beyond the past cone (the cone is regular up to y < 2/3) and cut it off. (i) to (iii) hold.
- The file states correctly that these are black hole data and not a counterexample to weak censorship. "Trapped spheres accumulate at O_f" is quoted from LIMITS.md Theorem 3: not checked.

6.5 **Consequence 6.4 of the file** holds. It is a logical statement: an implication whose hypothesis holds on 𝒪 and whose conclusion fails on 𝒪 is false.

## 7. Numerical test in 5.4 of the file

I ran `bump.py` and `frw.py` again. The output is identical to the logs, except for the time line.
- At β = 0.4 with the minus sign, a trapped sphere is found at one width and only at 1601 rays. At 801 rays none is found, on both lines. So this entry is not confirmed by two grids. The table should say so.
- At β = 0.8 and 1.5 every run is unresolved. "This agrees with a border at 0.63" is too strong. The test does not contradict it, and it does not support it. No theorem uses this test.

## 8. Prior work

8.1 **Channels.** INSPIRE forward lists since mid-2025 of math/9901147, 1710.02922, 2402.16250, 2210.11325, 2605.16235, 2605.16095, 2508.07655, and 2612.33501. arXiv keyword and author queries. Text search in five full papers (2605.19143, 2612.33501, 2402.16250v2, 2508.07655, 2605.16235). Seven web searches. Zenodo and GitHub search interfaces. One author page, and one author's GitHub repository list. Limits: some arXiv queries returned an empty list, probably because of rate limits, the Zenodo search returned almost only unrelated items, and MathSciNet was not used. This is not a complete search.

8.2 **Not found:** a censorship or instability theorem for a *whole class* C^{0,β} or W^{1,q}, q > 1, in 3+1 dimensions, or a universal linear lower bound for the blueshift at first singular points of smooth data in 3+1 dimensions.

8.3 **Closest results. The first one is important, and GROWTH_A does not cite it.**

| source | content | relation |
|---|---|---|
| Cicortas, [2605.19143](https://arxiv.org/abs/2605.19143), Prop. 5.1, (1.15), Theorem 1.1 | 2+1 dimensions, Λ < 0: every first singularity at the center has b(u) ≥ 2 log(u₀/u). So the blueshift is linear in log time with a universal rate, and this gives an open dense set of good data in C^k, k ≥ 2 | **Same structure as Theorem 2 ⇒ Theorem 3.** There a mass gap gives an explicit rate. The paper says that a smoother topology is open in 3+1 dimensions. It must be cited as the model of the argument |
| An–Tan [2402.16250](https://arxiv.org/abs/2402.16250) v2; An–Chen–He [2612.33501](https://arxiv.org/abs/2612.33501) | absolutely continuous class, codimension one, density of complete data | the class below Theorem 3 |
| Li [2508.07655](https://arxiv.org/abs/2508.07655), Theorem 1.1, Remark 1.7 | instability of the k-family in C^{p/(1−p)}, p < k²; Baire genericity from density plus Cauchy stability | single backgrounds; the Baire argument |
| Zheng [2605.16235](https://arxiv.org/abs/2605.16235), Theorem 1.3 | stability of the k-family, k small, in its localized Hölder class | different topology, no conflict |
| Li–Li–Zhu [2609.23357](https://arxiv.org/abs/2609.23357) | C^{1,α} non-spherical instability for a perfect fluid | different model |
| "A blueshift criterion for continuation of the spherically symmetric Einstein–scalar field system" (Anderson, Cicortas, Kehle, Li, Luk, Shlapentokh-Rothman, Van de Moortel) | listed as in preparation, according to a search summary; I did not see a text | could overlap with Theorem 2. Unknown |

8.4 No novelty statement should be made before the text of the last row is available.

## 9. Corrections to make

| place | change |
|---|---|
| 2.1, 5.1 | C99's h is the root of the mean square. New range p < m₀/(4(1+5m₀)) |
| 3.1, end | persistence of smoothness |
| 3.2, header | add NOLIMIT.md 3.2 to the inputs |
| 3.2, step 3 | φ_C′ = −ζ_C; first fixed η, then a diagonal choice of η_n |
| 3.2, step 4 | say that R is fixed during the selection, and K_nη_n^{1−ε} → 0 |
| 1.4, 5.2 | write "there is a universal β₀ > 0 such that for 0 < β < β₀". Separate "meager" from "null infinity complete", which needs Theorem 18 |
| 5.4 | β = 0.4, minus sign: not confirmed at 801 rays; delete "agrees with a border at 0.63" |
| 6.2 | generalized modes T·e^{−4nT/3}; algebraic multiplicity 2 |
| 1.9, 5.2, 8 | cite Cicortas 2605.19143 |

## 10. Not checked

The theorems of 1991 and 1993 (used as quoted); arXiv:2612.33501 (accepted as given); Theorems 12, 14.2, 18, 20.4 of the other body (texts not opened; 12, 14.2, and 20.4 have a replacement in 5.2 and 5.4, 18 has none); LIMITS.md Theorem 3; the remarks in Section 7 of the file that concern unknown echoing solutions.

## 11. Files (`review_growth_a/`)

`spectrum_k13.py`, `spectrum_k13.log` (6.1, 17 s); `jordan.py`, `jordan.log` (6.2); `bump_rerun.log` (Section 7). Run the first two inside the folder with `../.venv/bin/python`.

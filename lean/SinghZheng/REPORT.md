# Lean check of the Singh–Zheng step at σ = −1

Date: 2026-12-29. Paper: arXiv:2605.16095v1 (only version on arXiv on this date), read as arXiv HTML. The download is deleted.
Lean 4.38.0-rc2, Mathlib from the existing cache. Files: `lean/SinghZheng/{Exponent,Cone,Main,Witness,Audit}.lean`, `lean/SinghZheng.lean`. The only change to an existing file is the entry `[[lean_lib]] name = "SinghZheng"` in `lean/lakefile.toml`.

Symbols: k is the self-similarity parameter, q_k = 1 − k², σ is the Laplace variable, z ∈ [−1, 0], the center is z = −1, the cone is z = 0. r̊ is the background radius profile, λ₀ = r̊′(0). r̂_out and Ψ̂_out are the two outgoing solutions of Proposition 5.26. "Field shift" means the solution (0, r̊) at σ = −1. 𝒲 is the determinant (5.100).

## 1 Result

1.1 Lean proves that a set of statements printed in the paper is contradictory. The set is: the form (5.7) of the equation with (5.9), (5.10), (5.12), (5.13); Proposition 5.26 near σ = −1; the facts that (0, r̊) solves the equation at σ = −1 and that r̊ is C² with r̊(0) = 1 and λ₀ ≠ 0; and Lemma 5.36.

1.2 If the statements other than Lemma 5.36 are accepted, then Lemma 5.36 is false at σ = −1. The counterexample is the paper's own solution (0, r̊).

1.3 Under the same statements, "(0, r̊) is a multiple of Ψ̂_out,−1" (proof of Proposition 5.38) is false. Definition 5.39, Ψ̂_out,−1 = (0, a_* r̊), is also false. This does not use Lemma 5.36 or any definition of "outgoing".

1.4 Lean alone cannot say which statement of the set is the wrong one. A defender can reject Proposition 5.26 at σ = −1 instead of Lemma 5.36. That does not save Proposition 5.38, because Lemma 5.35 (one zero, Rouché's theorem) needs the holomorphy at σ = −1 from Proposition 5.26.

1.5 Lean does **not** prove 𝒲(−1, −1) ≠ 0. It does not prove that Proposition 5.38 or Theorems 3.1 and 3.2 are false as statements. It does not prove that a growing mode exists.

1.6 `SZ_CONFLICT.md` did not misread the paper in a way that changes its conclusion. It has one gap, which is now closed (Section 5).

## 2 What is kernel-checked

Build: `cd <repo>/lean && lake build SinghZheng`. Result: `Build completed successfully (18489 jobs)`. There is no `sorry`, no `axiom`, and no `native_decide`. `#print axioms` gives `[propext, Classical.choice, Quot.sound]` for all 21 theorems in `Audit.lean`.

| Layer | Status | Theorems |
|---|---|---|
| 2.1 exponent arithmetic | checked | `ingoingExp_eq_one_iff`, `ingoingExp_eq_zero_iff`, `ingoingExp_at_neg_q`, `ingoingExp_at_neg_q_mem`, `lemmaAlpha_isLeast` |
| 2.2 regularity test | checked | `ingoing_C2_at_neg_one`, `regularity_test` |
| 2.3 not proportional | checked, for the full system, with the slope derived and not assumed | `slope_off_neg_one`, `psi_out_first_component`, `shift_not_multiple`, `def_5_39_fails` |
| 2.4 Lemma 5.36 | checked: contradiction with the printed facts for the full system; explicit closed-form solution for the model system (5.14) | `shift_not_in_span`, `lemma_5_36_fails`, `no_reading_of_outgoing`, `model_solution`, `model_counterexample` |
| Transcription tests | checked | `shift_solves`, `cone_rows`, `cone_mu`, `printed_consistent`, `printed_nonempty` |

2.1 The full-system existence of the ingoing solution r̂_in was not formalized. It is not needed, because (0, r̊) is the counterexample.

2.2 How the slope proof works. For σ ≠ −1, let z → 0 in the first row (5.7). The coefficients N_i, h_i vanish and the second derivative is bounded. So (1+σ)·slope is fixed, and the factor 1+σ cancels. This gives the value ã_{1,σ}. Because Ψ̂_out,σ(z) is continuous in σ at −1 and the second derivatives are bounded uniformly near −1, the slope passes to the limit. The first component of Ψ̂_out,−1 is (−2k³λ₀/q_k)(−z) + O(z²).

2.3 The hypotheses are consistent. `printed_consistent` gives an explicit instance for every 0 < k² < 1/3 and 0 < η < 1/2. So the theorems are not empty statements. The instance is a test object and not the spacetime of the paper.

## 3 Faithfulness table

| Lean theorem | Plain reading | Printed source | What a human must accept |
|---|---|---|---|
| `ingoingExp_eq_one_iff` | −(k²+σ)/q_k = 1 if and only if σ = −1 | exponent in (5.48), (5.61) | the exponent was copied by hand |
| `ingoingExp_eq_zero_iff` | it is 0 if and only if σ = −k² | same | same |
| `ingoingExp_at_neg_q`, `_mem` | at σ = −q_k it is (1−2k²)/(1−k²), strictly between 0 and 1 for 0 < k² < 1/3 | the value excluded in Lemma 5.36 | nothing more |
| `lemmaAlpha_isLeast`, `lemmaAlpha_at_neg_one` | α = floor(x)+1 is the smallest natural number larger than x ≥ 0; α = 2 at σ = −1 | "α is the smallest integer larger than …" | "larger" means strictly larger. If it meant "at least", then α = 1 and the test is weaker still |
| `ingoing_C2_at_neg_one` | at σ = −1, (−z)^exponent times a C² function is C² on [−1, 0] | proof of Lemma 5.36: r̂_in = (−z)^{…}(ℰ₃, 𝒪₃) with C² functions | C² up to z = 0 is `ContDiffOn ℝ 2` on the closed interval |
| `regularity_test` | the pure power fails C^α for real σ with exponent in (0,1) or (1,2), and passes at σ = −1 | same | pure power only, real σ only |
| `slope_off_neg_one` | for σ ≠ −1 near −1, the slope of the first component of Ψ̂_out,σ at the cone is −ã_{1,σ} in z | (5.44) and the formula for ã_{1,σ} | hypotheses `Printed` (Section 4) |
| `psi_out_first_component` | first component of Ψ̂_out,−1 = (−2k³λ₀/q_k)(−z) + O(z²) | same, at σ = −1 | same |
| `shift_not_multiple` | (0, r̊) = c Ψ̂_out,−1 holds for no complex c, already on [−1/2, 0] | Proposition 5.38: "is a multiple of Ψ̂_out,−1" | same |
| `def_5_39_fails` | no constant a_* gives Ψ̂_out,−1 = (0, a_* r̊) | Definition 5.39 | same |
| `shift_not_in_span` | (0, r̊) = A r̂_out,−1 + B Ψ̂_out,−1 holds for no A, B | (5.113) with C = D = 0 | same |
| `lemma_5_36_fails` | Lemma 5.36, for all σ in the strip except −q_k, is false | Lemma 5.36 | "outgoing" is read as C = D = 0 in (5.113), as in the paper's proof; the exponent is read by its real part for complex σ |
| `no_reading_of_outgoing` | for any condition "Out": if all C² solutions satisfy Out, then not all solutions with Out are combinations of r̂_out,−1 and Ψ̂_out,−1 | the two uses in the proof of Proposition 5.38 | same hypotheses |
| `model_solution` | (−z, 1/(kλ₀)) solves 𝓛_p = 0 at σ = −1 exactly | (5.14) with (5.9)–(5.11) | (5.14) was transcribed by hand |
| `model_counterexample` | that solution is C^∞ and is not a combination of r_{+,−1} and Ψ_{+,−1} | (5.39), (5.40), (5.44) | values and first slope of r₊, Ψ₊ are hypotheses. The paper states Lemma 5.36 for 𝓛 and not for 𝓛_p |
| `shift_solves` | (0, r̊, 0) at σ = −1 satisfies (5.2) and (5.4) identically; (5.3) becomes (5.114) | proof of Proposition 5.38, (5.114) | (5.2)–(5.4) were transcribed term by term; (5.114) itself is not proved |
| `cone_rows` | (5.2)–(5.4) at z = 0, with m̂ eliminated, give d₁, d₂, d₃ as printed | (5.9)–(5.11) | terms with a factor z are 0 at z = 0; real σ. This makes a misprint in d₁ or d₂ very unlikely |
| `cone_mu` | μ̊(0) = k²/(1+k²) | (2.9) at v = 0 | the reduction of (2.9) by Proposition 2.1 is by hand |

## 4 Hypotheses taken from the paper (structure `Printed`)

These are assumed and not proved. Each is equal to a printed statement or weaker than it.

| Field | Printed source | Difference from print |
|---|---|---|
| `Solves` | (5.7)–(5.8), Proposition 5.5 | none; differentiability twice on (−1, 0) is stated explicitly |
| `N_bd`, `h_bd` | (5.12), (5.13) | ε = 1/2, constant may depend on σ, only on (−1/2, 0): weaker |
| `r_solves`, `p_solves` | Proposition 5.26 | none |
| `r_lead`, `p_lead` | (5.86)–(5.88) | ε = 1/4, constant may depend on σ, only on [−1/2, 0]: weaker |
| `p_holo` | "Z_{i,σ}(z) are holomorphic functions of σ in the region" | only Ψ̂_out: weaker |
| `p_C2` | (5.90) | only near σ = −1 and on (−1/2, 0), with one bound M: weaker |
| `rc_C2`, `rc_center`, `rc_cone`, `rc_slope`, `lam_ne` | Proposition 2.1 | λ₀ ≠ 0 is read from "λ_k ≈ (−u)^{k²}" |
| `shift_solves` | proof of Proposition 5.38, around (5.114) | none |

All bounds are assumed only for z ≥ −1/2. So a problem of the printed bounds at the center does not affect the theorems.

## 5 Differences from SZ_CONFLICT.md

5.1 **Gap, now closed.** SZ_CONFLICT.md 4.2 uses (5.44) for Ψ̂_out. The paper prints (5.44) for the solution Ψ_{+,σ} of the model equation 𝓛_p = 0. The solution Ψ̂_out,σ of the full equation 𝓛 = 0 has only the bound (5.88) in print, and that bound does not fix a slope. `slope_off_neg_one` and `psi_out_first_component` derive the same slope for the full equation. The conclusion of SZ_CONFLICT.md stays.

5.2 A sign in the paper is not consistent. (2.23), (2.27), and (5.3) give the term −k ∂_z r̂_p on the left side. (5.8) prints +k dr̂_p/dz. A hand derivation from □φ = 0 gives +k, so (5.8) is right. The first row and all main theorems do not use this sign. SZ_CONFLICT.md does not mention it.

5.3 (5.90) with p = 1 cannot hold for σ → −q_k and z → 0 (hand argument). The right side tends to 0 there, but the printed Ã_{1,σ} tends to −k²λ₀(1+2k²)/q_k ≠ 0. The Lean hypotheses use (5.90) only near σ = −1.

## 6 Search for a reading that saves the paper

No such reading was found.

| Attempt | Outcome |
|---|---|
| 6.1 "Outgoing" by Definition 5.7 (leading term spanned by (1,0), (0,1)) | (0, r̊) is then outgoing. But the paper says before Lemma 5.36 that the leading term is "not enough to tell". The next step, "a multiple of Ψ̂_out,−1", stays false |
| 6.2 "Outgoing" means C² at σ = −1 | Lemma 5.36 is then true there by definition. But the C² solutions then include more than the combinations of r̂_out,−1 and Ψ̂_out,−1, so 𝒲 = 0 does not follow |
| 6.3 Any other definition of "outgoing" | `no_reading_of_outgoing` excludes all definitions at once, given `Printed` |
| 6.4 Higher regularity in the lemma | The paper has r̊ ∈ C^{2,p_k k²} only. A test above that class rejects (0, r̊) itself |
| 6.5 A hypothesis that excludes σ = −1 | None. Lemma 5.36 excludes only −q_k, and Proposition 5.38 applies the lemma at σ = −1 |
| 6.6 Another normalization of Ψ̂_out at the single value σ = −1 | Possible, but the family is then not continuous at σ = −1, and Lemma 5.35 needs holomorphy |
| 6.7 λ₀ = 0 or k = 0 | Excluded by Proposition 2.1 and by "k ≠ 0" |
| 6.8 A misprint in d₁ or d₂ | `cone_rows` derives both from (5.2) and (5.4) |
| 6.9 A later remark or correction | All 16 lines of the text that contain σ = −1 were read, and the use of the resolvent in Section 6 from Proposition 6.4 to (6.26). The rest of the paper was not read line by line. None repairs the step. Section 5.9 uses Proposition 5.38 again. Only v1 exists |

6.10 The factor in the paper's proof of Lemma 5.36 is (−z)^{−σ/q_k}. It belongs to Ψ̂_in. The proof does not treat r̂_in, whose exponent at σ = −1 is exactly 1.

## 7 Numerical test (not a proof)

`slope_check.py` integrates the full linearized system of `kss.py` from −z = 10⁻¹³ with zero first-order terms, so that the equation must produce the slope. It reads the slope at −z = 10⁻⁵.

7.1 For σ = −0.55, −0.45, −0.35, −0.25 and k² = 0.01, 0.05, 0.1, the slope agrees with the printed ã_{1,σ} to a relative error of 4·10⁻⁴ or less.

7.2 Extrapolation in σ to −1, against −2k³λ₀/q_k:

| k² | extrapolated | formula |
|---|---|---|
| 0.01 | −0.00205 | −0.00197 |
| 0.05 | −0.02114 | −0.02103 |
| 0.1 | −0.05634 | −0.05626 |

7.3 This agrees with SZ_CONFLICT.md. It depends on `linmat` in `kss.py`, so it is not independent of the project's linearization. `wronskian.log` (𝒲(−1, −1) ≈ −2k²) was not rerun.

## 8 Verbatim text

The formulas are the LaTeX text in the arXiv HTML. Only page layout was removed.

8.1 Regularity classes, Definition 2.2 (Section 2.5). Lemma 5.36 itself uses C_z^α with an integer α, and not this class.
```
Definition 2.2.
Let $\alpha\in(1,2)$ , $\gamma\in(-\frac{1}{2},\frac{1}{2})$ , and $I:=[-1,0]$ . We can define
(2.30)
$\displaystyle\mathcal{C}^{\alpha,\delta}_{N}(I):$
$\displaystyle=\left\{f(z):I\rightarrow\mathbb{R}|f\in C_{z}^{N}(I\backslash\{0\})\cap C_{z}^{1}(I),\ |z|^{j-\alpha}\frac{d^{j}f}{dz^{j}}\in C_{z}^{0,\delta},\ 2\leq j\leq N\right\},$
(2.31)
```
8.2 The equation and constants, Proposition 5.3 (Section 5.1), (5.7)–(5.13).
```
Proposition 5.3.
The equations (5.2)-(5.4) can be written as:
(5.7)
$\displaystyle q_{k}z\frac{d^{2}\hat{r}_{p}}{dz^{2}}+(1+\sigma)\frac{d\hat{r}_{p}}{dz}+d_{1}\hat{r}_{p}+d_{2}\hat{\Psi}_{p}=$
$\displaystyle N_{1}(\sigma,z)\frac{d\hat{r}_{p}}{dz}+N_{2}(\sigma,z)\frac{d\hat{\Psi}_{p}}{dz}+h_{1}(\sigma,z)\hat{r}_{p}+h_{2}(\sigma,z)\hat{\Psi}_{p},$
(5.8)
$\displaystyle q_{k}z\frac{d^{2}\hat{\Psi}_{p}}{dz^{2}}+k\frac{d\hat{r}_{p}}{dz}+(q_{k}+\sigma)\frac{d\hat{\Psi}_{p}}{dz}+d_{3}\hat{\Psi}_{p}=$
$\displaystyle N_{3}(\sigma,z)\frac{d\hat{r}_{p}}{dz}+N_{4}(\sigma,z)\frac{d\hat{\Psi}_{p}}{dz}+h_{3}(\sigma,z)\hat{r}_{p}+h_{4}(\sigma,z)\hat{\Psi}_{p}.$
where $d_{i}$ are constants
(5.9)
$\displaystyle d_{1}=-\left(k^{2}(2+k^{2})+k^{2}\sigma\right)\lambda_{0}\frac{\sigma+1}{\sigma-k^{2}},$
(5.10)
$\displaystyle d_{2}=-\frac{2k\lambda_{0}(1+k^{2})}{\sigma-k^{2}}(\sigma+1),$
(5.11)
$\displaystyle d_{3}=k^{2}\lambda_{0},$
and $N_{i}(\sigma,z)$ are complex-valued functions depending on $\sigma,k$ and the background spacetime, satisfying the following estimate:
(5.12)
$\displaystyle|N_{i}(\sigma,z)|\lesssim_{\eta}\frac{k}{\epsilon}(-z)^{1-\epsilon}.$
Here $h_{i}(\sigma,z)$ are holomorphic functions of $\sigma$ and $z$ for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ , satisfying:
(5.13)
$|h_{1}(\sigma,z)|\lesssim_{\eta}\frac{k|\sigma|}{\epsilon}(-z)^{1-\epsilon},\quad|h_{2}(\sigma,z)|\lesssim_{\eta}\frac{k}{\epsilon}(-z)^{1-\epsilon},\quad|h_{3}(\sigma,z)|\lesssim_{\eta}\frac{k|\sigma|}{\epsilon}(-z)^{1-\epsilon},\quad|h_{4}(\sigma,z)|\lesssim_{\eta}\frac{k}{\epsilon}(-z)^{1-\epsilon}.$
```
8.3 Outgoing and ingoing, Definition 5.7 (Section 5.2).
```
Definition 5.7.
We call a solution $(f,g)$ to (5.16)-(5.17) with the leading order term when $z\rightarrow 0$ spanned by $(1,0)$ and $(0,1)$ an outgoing solution; $(f,g)$ with leading order term when $z\rightarrow 0$ spanned by
$((-z)^{-\frac{k^{2}+\sigma}{q_{k}}},\frac{1}{k}(-z)^{-\frac{k^{2}+\sigma}{q_{k}}}),\quad(0,(-z)^{-\frac{\sigma}{q_{k}}})$
an ingoing solution.
```
8.4 Model outgoing solutions, Proposition 5.14 (Section 5.3), with (5.42)–(5.45) from its proof.
```
Proposition 5.14.
For $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}\backslash\{-q_{k}\}$ , there exist two linearly independent outgoing solutions
$\mathbf{r}_{+,\sigma}=\begin{bmatrix}\mathbf{r}_{+,\sigma}^{(1)}\\[5.0pt]
\mathbf{r}_{+,\sigma}^{(2)}\end{bmatrix},\ \mathbf{\Psi}_{+,\sigma}=\begin{bmatrix}\mathbf{\Psi}_{+,\sigma}^{(1)}\\[5.0pt]
\mathbf{\Psi}_{+,\sigma}^{(2)}\end{bmatrix}$
to the equation $\mathcal{L}_{p}(f,g)=0$ , having the following expansions:
(5.39)
$\displaystyle\mathbf{r}_{+,\sigma}=\begin{bmatrix}\mathbf{r}_{+,\sigma}^{(1)}\\[5.0pt]
\mathbf{r}_{+,\sigma}^{(2)}\end{bmatrix}$
$\displaystyle=\begin{bmatrix}1\\
\frac{kq_{k}}{\sigma}\end{bmatrix}+(-z)\left(\sum_{n=1}^{\infty}\begin{bmatrix}\bar{a}_{n,\sigma}\\
\bar{A}_{n,\sigma}\end{bmatrix}(-z)^{n-1}\right),$
(5.40)
$\displaystyle\mathbf{\Psi}_{+,\sigma}=\begin{bmatrix}\mathbf{\Psi}_{+,\sigma}^{(1)}\\[5.0pt]
\mathbf{\Psi}_{+,\sigma}^{(2)}\end{bmatrix}$
$\displaystyle=\begin{bmatrix}0\\
1+\frac{\sigma}{q_{k}}\end{bmatrix}+(-z)\left(\sum_{n=1}^{\infty}\begin{bmatrix}\widetilde{a}_{n,\sigma}\\
\widetilde{A}_{n,\sigma}\end{bmatrix}(-z)^{n-1}\right),$
where $\bar{a}_{n,\sigma},\bar{A}_{n,\sigma},\widetilde{a}_{n,\sigma},\widetilde{A}_{n,\sigma}$ are holomorphic functions in $\sigma$ for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ and satisfy the estimates:
(5.41)
$|\bar{a}_{n,\sigma}|\leq C\frac{k^{n}}{n!},\quad|\bar{A}_{n,\sigma}|\leq C\frac{k^{n}}{n!},\quad|\widetilde{a}_{n,\sigma}|\leq C\frac{k^{n}}{n!},\quad|\widetilde{A}_{n,\sigma}|\leq C\frac{k^{n}}{n!}.$
```
```
Substituting the values of $\alpha_{i}$ (5.18) in $\mathcal{L}_{p}$ , we have
(5.42)
$\displaystyle(1+\sigma)a_{1}=-\left(k^{2}\sigma+k^{2}(2+k^{2})\right)\lambda_{0}\frac{\sigma+1}{\sigma-k^{2}}a_{0}-\frac{2k\lambda_{0}(1+k^{2})}{\sigma-k^{2}}(\sigma+1)A_{0},$
(5.43)
$\displaystyle(q_{k}+\sigma)A_{1}+ka_{1}=k^{2}\lambda_{0}A_{0}.$
By (5.42), the dangerous coefficient $1+\sigma$ will be canceled. Hence, we have
(5.44)
$\displaystyle a_{1}$
$\displaystyle=-\left(k^{2}\sigma+k^{2}(2+k^{2})\right)\frac{\lambda_{0}}{\sigma-k^{2}}a_{0}-\frac{2k\lambda_{0}(1+k^{2})}{\sigma-k^{2}}A_{0},$
(5.45)
$\displaystyle A_{1}$
$\displaystyle=\frac{\lambda_{0}(k^{2}A_{0}+k^{3}a_{0})}{(\sigma-k^{2})(q_{k}+\sigma)}\left(\sigma+(2+k^{2})\right).$
Hence, if $(a_{0},A_{0})=\left(1,\frac{kq_{k}}{\sigma}\right)$ , we have
$\bar{a}_{1,\sigma}=a_{1}=-k^{2}\lambda_{0}\frac{\sigma+2+k^{2}}{\sigma-k^{2}}-\frac{2k^{2}\lambda_{0}(1+k^{2})q_{k}}{(\sigma-k^{2})\sigma},\quad\bar{A}_{1,\sigma}=A_{1}=\frac{\lambda_{0}k^{3}}{(\sigma-k^{2})\sigma}(\sigma+k^{2}+2),$
which shows that $\bar{a}_{1,\sigma}$ and $\bar{A}_{1,\sigma}$ are holomorphic functions for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ . Similarly, if $(a_{0},A_{0})=\left(0,1+\frac{\sigma}{q_{k}}\right)$ , we have
$\widetilde{a}_{1,\sigma}=a_{1}=-\frac{2k\lambda_{0}(1+k^{2})}{\sigma-k^{2}}\left(1+\frac{\sigma}{q_{k}}\right),\quad\widetilde{A}_{1,\sigma}=A_{1}=\frac{k^{2}\lambda_{0}(\sigma+k^{2}+2)}{q_{k}(\sigma-k^{2})},$
which shows that $\widetilde{a}_{1,\sigma}$ and $\widetilde{A}_{1,\sigma}$ are holomorphic functions for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ . The holomorphicity of $\bar{a}_{n,\sigma},\bar{A}_{n,\sigma},\widetilde{a}_{n,\sigma},\widetilde{A}_{n,\sigma}$ and the estimate (5.41) follow inductively. This concludes the proof.
```
8.5 Ingoing solutions, Corollary 5.20 (Section 5.4), (5.61)–(5.62).
```
Corollary 5.20.
For $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ , there exist two linearly independent solutions
$\hat{\mathbf{r}}_{in,\sigma}=\begin{bmatrix}\hat{\mathbf{r}}_{in,\sigma}^{(1)}\\
\hat{\mathbf{r}}_{in,\sigma}^{(2)}\end{bmatrix},\quad\hat{\mathbf{\Psi}}_{in,\sigma}=\begin{bmatrix}\hat{\mathbf{\Psi}}_{in,\sigma}^{(1)}\\
\hat{\mathbf{\Psi}}_{in,\sigma}^{(2)}\end{bmatrix}$
to the equation $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ , having the following expansions:
(5.61)
$\displaystyle\hat{\mathbf{r}}_{in,\sigma}$
$\displaystyle=(-z)^{-\frac{k^{2}+\sigma}{q_{k}}}\begin{bmatrix}1\\
\frac{1}{k}\end{bmatrix}+O_{k,\sigma}((-z)^{-\frac{k^{2}+\sigma}{q_{k}}+1}),$
(5.62)
$\displaystyle\hat{\mathbf{\Psi}}_{in,\sigma}$
$\displaystyle=(-z)^{-\frac{\sigma}{q_{k}}}\begin{bmatrix}0\\
1\end{bmatrix}+O_{k,\sigma}((-z)^{-\frac{\sigma}{q_{k}}+1}).$
```
8.6 Ψ̂_out, Proposition 5.26 (Section 5.5.3), (5.86)–(5.90).
```
Proposition 5.26.
For $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}\backslash\{-q_{k}\}$ , there exist two linearly independent solutions
$\hat{\mathbf{r}}_{out,\sigma}=\begin{bmatrix}\hat{\mathbf{r}}_{out,\sigma}^{(1)}\\
\hat{\mathbf{r}}_{out,\sigma}^{(2)}\end{bmatrix},\quad\hat{\mathbf{\Psi}}_{out,\sigma}=\begin{bmatrix}\hat{\mathbf{\Psi}}_{out,\sigma}^{(1)}\\
\hat{\mathbf{\Psi}}_{out,\sigma}^{(2)}\end{bmatrix}$
to the equation $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ , having the following expansions:
(5.86)
$\displaystyle\hat{\mathbf{r}}_{out,\sigma}$
$\displaystyle=\begin{bmatrix}\hat{\mathbf{r}}_{out,\sigma}^{(1)}\\
\hat{\mathbf{r}}_{out,\sigma}^{(2)}\end{bmatrix}=\begin{bmatrix}1\\
\frac{kq_{k}}{\sigma}\end{bmatrix}+\begin{bmatrix}Z_{1,\sigma}\\
Z_{2,\sigma}\end{bmatrix}(z),$
(5.87)
$\displaystyle\hat{\mathbf{\Psi}}_{out,\sigma}$
$\displaystyle=\begin{bmatrix}\hat{\mathbf{\Psi}}^{(1)}_{out,\sigma}\\
\hat{\mathbf{\Psi}}_{out,\sigma}^{(2)}\end{bmatrix}=\begin{bmatrix}0\\
1+\frac{\sigma}{q_{k}}\end{bmatrix}+\begin{bmatrix}Z_{3,\sigma}\\
Z_{4,\sigma}\end{bmatrix}(z),$
where $Z_{i,\sigma}(z)$ are holomorphic functions of $\sigma$ in the region $\mathbb{I}_{[-1-\eta,-\eta]}$ with the estimate:
(5.88)
$\left|Z_{i,\sigma}(z)\right|\leq\frac{C}{\epsilon}k(-z)^{1-2\epsilon}.$
Moreover, we have the following estimates for $\hat{\mathbf{r}}_{out,\sigma}$ and $\hat{\mathbf{\Psi}}_{out,\sigma}$ :
(5.89)
$\displaystyle\left|\partial_{z}^{p}\hat{\mathbf{r}}_{out,\sigma}\right|\leq C|\sigma|^{p},\quad 0\leq p\leq 2,$
(5.90)
$\displaystyle\left|\partial_{z}^{p}\hat{\mathbf{\Psi}}_{out,\sigma}\right|\leq C|\sigma|^{p}\left(\left|1+\frac{\sigma}{q_{k}}\right|+k|z|^{1-2\epsilon}\right),\quad 0\leq p\leq 2.$
```
8.7 Text before Lemma 5.36, Lemma 5.36, and its proof (Section 5.8).
```
Since for $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}$ , if $A_{1}\neq 0,A_{2}\neq 0$ , the asymptotic behavior of the outgoing branch will be the leading order. In other words, it is not enough to tell whether a solution $(\hat{r}_{p},\hat{\Psi}_{p})$ to the equation $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ is outgoing or not by only looking at the leading order asymptotic behavior at $z=0$ . In the analysis of the scattering resonance, to show $\mathcal{W}(\sigma,-1)=0$ for some $\sigma$ , our approach is to construct a special solution to $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ that satisfies the Dirichlet boundary condition at $z=-1$ and the outgoing boundary condition at $z=0$ . In view of this purpose, we shall establish a sharp criterion for functions $(f,g)$ to satisfy the outgoing boundary condition. Therefore, we provide the following lemma, which connects the outgoing solution with its regularity on the outgoing cone $\{u=-1\}$ under self-similar coordinates.
Lemma 5.36 (Regularity perspective on outgoing boundary conditions).
Fix $\sigma\in\mathbb{I}_{[-1-\eta,-\eta]}\backslash\{-q_{k}\}$ . Then $(\hat{r}_{p},\hat{\Psi}_{p})$ satisfies the outgoing boundary condition if and only if $(\hat{r}_{p},\hat{\Psi}_{p})\in C_{z}^{\alpha}$ up to $z=0$ , where $\alpha$ is the smallest integer larger than $-\frac{\sigma+k^{2}}{q_{k}}$ .
Proof.
By our construction of the outgoing and ingoing solutions to $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ , we can expand the solution $(\hat{r}_{p},\hat{\Psi}_{p})$ as
(5.113)
$\begin{bmatrix}\hat{r}_{p}\\
\hat{\Psi}_{p}\end{bmatrix}=A\hat{\mathbf{r}}_{out,\sigma}+B\hat{\mathbf{\Psi}}_{out,\sigma}+C\hat{\mathbf{r}}_{in,\sigma}+D\hat{\mathbf{\Psi}}_{in,\sigma}.$
Using the expansion of the outgoing and ingoing solutions, for $\sigma\neq-q_{k}$ , we have
$\displaystyle\hat{\mathbf{r}}_{out}=\begin{bmatrix}\mathcal{E}_{1}(z)\\
\mathcal{O}_{1}(z)\end{bmatrix},\quad\hat{\mathbf{\Psi}}_{out}=\begin{bmatrix}\mathcal{E}_{2}(z)\\
\mathcal{O}_{2}(z)\end{bmatrix},$
$\displaystyle\hat{\mathbf{r}}_{in}=(-z)^{-\frac{k^{2}+\sigma}{q_{k}}}\begin{bmatrix}\mathcal{E}_{3}(z)\\
\mathcal{O}_{3}(z)\end{bmatrix},\quad\hat{\mathbf{\Psi}}_{in}=(-z)^{-\frac{\sigma}{q_{k}}}\begin{bmatrix}\mathcal{E}_{4}(z)\\
\mathcal{O}_{4}(z)\end{bmatrix},$
where $\mathcal{E}_{i}(z)$ and $\mathcal{O}_{i}(z)$ are $C^{2}$ functions up to $z=0$ . It is immediate to see that if $(\hat{r}_{p},\hat{\Psi}_{p})$ is outgoing, then $(\hat{r}_{p},\hat{\Psi}_{p})$ is $C^{2}$ up to $z=0$ . However, if $(\hat{r}_{p},\hat{\Psi}_{p})$ has the ingoing branch, then due to the presence of $(-z)^{-\frac{\sigma}{q_{k}}}$ , the regularity of $(\widetilde{r}_{p},\widetilde{\Psi}_{p})$ at $z=0$ will be strictly less than $C_{z}^{\alpha}$ . Hence, we can conclude the proof of this lemma.
```
8.8 Proposition 5.38, its proof, and Definition 5.39 (Section 5.8). (0, r̊) is introduced here.
```
Proposition 5.38.
Let $k$ be sufficiently small. In the region $\mathbb{I}_{[-1-\eta,-\eta]}$ , $\mathcal{W}(\sigma,-1)$ has only one zero at $\sigma=-1$ .
Proof.
Recall that $r_{k}=(-u)\mathring{r}(z)=e^{-s}\mathring{r}(z)$ . Substituting $(r_{p},\Psi_{p},m_{p})=(0,r_{k},0)$ in the equation (2.26)-(2.29), we have
(5.114)
$q_{k}z\frac{d^{2}\mathring{r}}{dz^{2}}+(q_{k}-1)\frac{d\mathring{r}}{dz}-\frac{\mu_{k}}{1-\mu_{k}}\frac{(\partial_{s}r_{k}+q_{k}z\partial_{z}r_{k})\partial_{z}r_{k}}{r_{k}^{2}}\mathring{r}=0$
Therefore, $(\hat{r}_{p},\hat{\Psi}_{p},\hat{m}_{p})=(0,\mathring{r}(z),0)$ solves the equations (5.2)-(5.4) with $\sigma=-1$ . Then $(\hat{r}_{p},\hat{\Psi}_{p})=(0,\mathring{r}(z))$ is a special solution to the equation $\mathcal{L}(\hat{r}_{p},\hat{\Psi}_{p})=0$ . Moreover, since $z=-1$ corresponds to the center of the spacetime, we have $(\hat{r}_{p},\hat{\Psi}_{p})(-1)=(0,\mathring{r}(-1))=(0,0)$ , which means that $(0,\mathring{r}(z))$ satisfies the Dirichlet boundary condition. Since $\mathring{r}\in C^{2}_{z}$ , we have that $(0,\mathring{r})$ also satisfies the outgoing boundary condition by Lemma 5.36.
Then by our construction, $\begin{bmatrix}0\\
\mathring{r}(z)\end{bmatrix}$
is a multiple of $\hat{\mathbf{\Psi}}_{out,-1}$ and a multiple of $\hat{\mathbf{\Psi}}_{dir,-1}$ . Therefore, $\hat{\mathbf{\Psi}}_{out,\sigma}$ and $\hat{\mathbf{\Psi}}_{dir,\sigma}$ is linearly dependent at $\sigma=-1$ . Then we have $\mathcal{W}(-1,-1)=0$ . Since by Lemma 5.35, $\mathcal{W}(\sigma,-1)$ has only one zero in $\mathbb{I}_{[-1-\eta,-\eta]}$ , we can conclude the proof of this Proposition.
The above proof motivates the following definition:
Definition 5.39.
For $\sigma=-1$ , define two constants $a_{*}$ and $b_{*}$ such that $\hat{\mathbf{\Psi}}_{out,-1}=(0,a_{*}\mathring{r})$ and $\hat{\mathbf{\Psi}}_{dir,-1}=(0,b_{*}\mathring{r})$ .
```

## 9 One-sentence scope

Lean establishes that the printed equation (5.7), Proposition 5.26 near σ = −1, and the printed facts about r̊ together contradict Lemma 5.36 and the step "(0, r̊) is a multiple of Ψ̂_out,−1"; Lean does not establish that those printed facts are true, that 𝒲(−1, −1) ≠ 0, or that the stability theorems are false.

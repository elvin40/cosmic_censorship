# The amplitude direction at a naked echoing solution (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center. One author, one session, no second reader. Scripts and logs: `amplitude/`.
Labels: PROVED (argument here, from the named inputs; not refereed), CONDITIONAL (statement named), NUMERICAL (double precision, no error bounds), CITED, CONJECTURE, OPEN, REFUTED.

**Notation** (EXIT_ECHO.md = "EE", SHARP2.md).
- Z = echoing solution, smooth at its past cone C, singular point O, period P in T = −log(u_*−u). h = ∂_r(rφ). S_T = linearized flow on C^k modulo constants, k > e+2, M = period map. a = μ/(1−μ).
- κ = mean of a on C, e = κ/(1−κ). Known rates "per t = −log r_C" have the shift of u_* at rate 1−κ. Rates "per T" have it at 1. The other rates agree, since T and t have the same period.
- Labels: y = cone, v = ingoing ray, both equal to twice the radius on the data cone, up to scale. K(y,v) = −log(2∂_vr). K_c(y) = K(y,y). V = first singular ray. **𝒟 = ∂_y + ∂_v.** Near O, e^{K_c} ~ (V−y)^{−e} ~ e^{κT} and V−y ~ e^{−(1−κ)T}.
- s = amplitude, data s·h. K̇ = s∂_sK at s = 1.
- **(E_lin)**, the ordering linearized at the one solution Z: K̇ ≥ c₀(e^K − 1) with some c₀ > 0, at labels near O. (The ordering (E) says c₀ = 2.)
- "Symmetries": ∂_TZ, E_tr = ∂_TZ + x∂_xZ, constants. N = number of growing modes other than E_tr.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | "Every naked smooth echoing solution has N ≥ 1." | **OPEN** without an assumption |
| 1.2 | **Theorem 1.** Let κ > 1/2, or let 𝒟K ≤ 0 at some label of the limit pattern near O. If (E_lin) holds at Z, there is a multiplier with abs(z) ≥ e^{κP} besides the symmetries. So N ≥ 1, with a rate at least κ. Neutral modes are not an escape. | implication PROVED (4.2); (E_lin) is OPEN |
| 1.3 | **Theorem 2 (where nakedness enters).** Let Z have a regular future cone with mean a₊ of a on it, and a₊ < κ. Then 𝒟K < 0 at some labels outside C. So Theorem 1 applies, without κ > 1/2 and without any property of K_c. | PROVED (4.3) |
| 1.4 | So for naked Z with a₊ < κ, the missing statement follows from **one** inequality along **one** orbit, (E_lin). For κ > 1/2 no sign is needed: it is sufficient that K̇_c is not O((V−y)^{−1}). | PROVED as implication |
| 1.5 | The control K = 1/3 has κ = 1/3, and 𝒟K > 0 at all labels, also outside C up to the trapped spheres. Theorem 1 does not apply, and (1+ε)·data returns to the same solution with a shifted singular ray. | sign PROVED; return NUMERICAL (6.1) |
| 1.6 | **The sigma model has κ = 0 on C for every smooth self-similar solution.** The blueshift that drives Theorem 1 is absent. This corrects PARITY.md 5.4 (iv), which lists "blueshift κ > 0" as a property that both models have. | PROVED (6.2), checked for n = 0, 1, 2 |
| 1.7 | Solutions 1, 2, 3: the coefficient of the amplitude perturbation in the **fastest** growing mode is nonzero, with one sign, at every sampled phase, on two resolutions. | NUMERICAL (5.1) |
| 1.8 | The coefficient in the slower modes changes sign with the phase in some cases. So "nonzero in every growing mode at every phase" is false. | NUMERICAL (5.1) |
| 1.9 | (E_lin) was tested at Z itself, inside and outside C. Smallest K̇/(2(e^K−1)) is 1.0012, at y → 0. Near O the ratio grows to 10⁷ and more. | NUMERICAL (5.2) |
| 1.10 | (1±ε)·data of solutions 1, 2, 3, ε = 0.001 to 0.1: the larger amplitude traps, the smaller one disperses. | NUMERICAL (5.3) |

1.11 **Plain meaning.** Make the wave of a repeating naked singularity slightly stronger. If that singularity were stable, the stronger wave would form the same singularity slightly earlier, and nothing else would change. We show that such a pure shift lowers the blueshift at some places outside the light cone, exactly because the singularity is visible. A stronger wave should only raise the blueshift. So a visible repeating singularity cannot be stable, if "stronger wave, more blueshift" holds for that one solution. That property is checked on the computer and not proved. The collapsing homogeneous solution, which is hidden, passes without contradiction, as it must.

 **Implication:** the open statement about modes is reduced to one inequality on one orbit, and the reduction passes both controls. **Verdict: good. It is not a proof of N ≥ 1.**

## 2. Prior work

2.1 *Channels:* web search (3 queries), Zenodo and GitHub search interfaces (5 queries), arXiv interface (1 query), text of arXiv:2612.15843 (searched for amplitude, transversality, codimension), a tool summary of arXiv:2508.07655 (first 100,000 characters) and of the abstract of arXiv:2609.04723. The search is short.

| source | content | relation |
|---|---|---|
| [Cicortas–Rodnianski 2612.15843](https://arxiv.org/abs/2612.15843), 2+1 dimensions, Λ < 0 | uses data (1−ε)φ on a late cone. "Decreasing the amplitude of the scalar field will decrease its energy", so the mass falls below the gap and the solution does not collapse. Codimension one is stated there as a next step | closest idea. The mass gap has no analog in 3+1 dimensions. No mode statement |
| [Li 2508.07655](https://arxiv.org/abs/2508.07655) | interior bumps of low regularity at the self-similar rough solutions | not an amplitude change |
| [Gundlach gr-qc/9604019](https://arxiv.org/abs/gr-qc/9604019), [Gundlach–Martín-García 0711.4620](https://arxiv.org/abs/0711.4620) | one growing mode; transversality of families is numerical | background |
| [Hernanz, repository critical-collapse](https://github.com/marcoshernanz/critical-collapse), Zenodo 25566023, 25605047 | computer-assisted, unrefereed, titles only today: solution 1, its single growing mode, mass law for one Gaussian family | solution 1 only |

2.2 *In this project already:* SHARP.md 3.3 (under (E), naked amplitudes with κ > 1/2 have measure zero on lines); SHARP2.md Theorems 1 and 4 (under (E_c), non-monotone K_c gives countable sets and transversality); EE Proposition 7 (abs(z) ≥ 1, needs the ordering on an interval). **New here:** the version at one orbit, the rate κ instead of abs(z) ≥ 1, the spectral statement for κ > 1/2, Theorem 2, and 1.6. I found none of these elsewhere. I claim no novelty.

## 3. Exact formulation

3.1 **Amplitude perturbation.** Let A(T₀) = Z(T₀,·) be the state of Z on the cone T₀, used as a perturbation of the data on that cone. Its evolution is S_{T−T₀}A(T₀). It is not Z(T): ∂_TA = L A − 𝒮, where 𝒮 is the second-order mass response (AMPLITUDE_CONE.md 1.2).

3.2 **Spectral splitting [PROVED; input EE Lemma 2.1].** Modulo constants,
 (3.1) A(T₀) = αE_tr + β∂_TZ + Σ_j c_jv_j + (rest that decays), the sum over the other modes with abs(z) ≥ 1.
- "A does not decay modulo the symmetries" means: some c_j ≠ 0. If N = 0 and no neutral mode exists, the sum is empty for *every* perturbation. So one phase T₀ with one c_j ≠ 0 is sufficient.
- c_j ≠ 0 with abs(z_j) > 1: N ≥ 1. Then data with limit Z are meager (EE Theorem 5, GROWTH_B.md 3.6.2).
- c_j ≠ 0 with abs(z_j) = 1 only: a neutral direction. Those theorems do not apply. Theorem 1 below excludes this outcome.

3.3 **Identity for the coefficient [PROVED].** Let ℓ be the left eigenvector of a mode with rate λ, continued periodically in the phase. Then c′ = λc − ⟨ℓ,𝒮⟩. So
 (3.2) c(T₀) = ∫₀^∞e^{−λσ}⟨ℓ,𝒮⟩(T₀+σ)dσ, and mean ⟨ℓ,𝒮⟩ = λ·mean c.
 *Proof.* ℓ satisfies the adjoint equation with the factor e^{λT} removed. Use 3.1, and integrate the bounded solution. ∎
- So c ≠ 0 at every phase if ⟨ℓ,𝒮⟩ has one sign. This is the averaging identity over one period. It has no sign by itself. It cannot create a mode, because it assumes ℓ.

3.4 **The naked interval.** If N = 0 without other neutral modes, s·h converges to Z for s near 1 (EE Addendum), and V(s) is C¹. In terms of V: *if V(s) is not Lipschitz at s = 1, then N ≥ 1 or a neutral mode exists.* The ordering gives V(1)−V(s) ≥ c(s−1)^{1/e} for s > 1. For e > 1 this is not Lipschitz.

## 4. The monotone quantity that is needed

4.1 **Lemma 1 (a pure shift, in labels) [PROVED].** *Let all multipliers except the symmetries satisfy abs(z) ≤ e^{mP}, m ≥ 0, m < κ. Then, at labels with (v−V)/(V−y) in a compact range inside the regular region of Z,*
 (4.1) K̇ = −V̇·𝒟K + O(T^q e^{mT}) if m < 1−κ, and K̇ = O(T^q e^{max(m,1−κ)T}) in all cases,
*V̇ = s∂_sV, some q.*
*Proof.*
1. *Shift.* Let the perturbed state on the data cone u₀ be the state of Z at u₀+ε. The new label of the ray v is v′ = 2r(u₀+ε,v). The normalized ∂_vr changes by a smooth function of v. So K̇ = −(w(y)∂_y + w(v)∂_v)K + O(1), w(v) = 2∂_ur(u₀,v). w is smooth, and (V−y)∂_yK, (v−V)∂_vK are bounded in the compact range. So w can be replaced by w(V) = V̇, with error O(1).
2. *∂_TZ and constants* change K by O(1), because K + (e log of the scale) is periodic.
3. *Rest w.* In rescaled variables its C^k norm is O(T^qe^{mT}). The displacement δx of a labeled ray solves δx′ = (1−½ḡ_x)δx − ½δḡ. Near C the homogeneous part grows with mean rate 1−κ. If m < 1−κ, the solution is a multiple of the homogeneous one plus O(T^qe^{mT}). The first part is again a change of V. log ∂_vr solves the differentiated equation. Labels outside the collar x ≤ X leave it a bounded time before they are used, so the linear equations add a bounded factor. ∎

4.2 **Theorem 1 [PROVED as an implication].** *Assume (E_lin), and (a) κ > 1/2, or (b) 𝒟K* ≤ 0 at some regular label of the limit pattern K* of Z. Then S has a multiplier abs(z) ≥ e^{κP} that is not from the symmetries.*
*Proof.* Only finitely many multipliers have abs(z) ≥ ρ₀, some ρ₀ < 1. If the claim is false, m < κ in Lemma 1.
- (a) K̇_c = O(T^qe^{max(m,1−κ)T}) = o(e^{κT}), since 1−κ < κ. (E_lin) gives K̇_c ≥ c·e^{κT}. Contradiction.
- (b) Let κ ≤ 1/2, so m < κ ≤ 1−κ. If V̇ ≤ 0, use the copies of the label of (b) at all scales. There −V̇𝒟K ≤ O(1). If V̇ > 0, use labels of the center with 𝒟K* > 0. They exist, because the mean of (V−y)𝒟K_c over a log-period is e > 0. In both cases K̇ ≤ O(T^qe^{mT}), against K̇ ≥ c·e^{κT}. ∎

- 4.2.1 *Weakest forms.* For every Z and every smooth perturbation of the data: if K̇_c ≠ O((V−y)^{−1}), then a mode with rate at least 1−κ exists (by (4.1)), so N ≥ 1. For κ > 1/2, (E_lin) gives this. In terms of ∂_vr it says: the derivative of ∂_vr at the center with respect to s does not tend to zero as fast as (V−y)^{e−1}. **No sign is needed.** For (b): K̇ ≥ 0 at two label patterns with opposite signs of 𝒟K*, if V̇ ≠ 0. Then the growth rate is at least 1−κ.
- 4.2.2 *Check on self-similar states.* K₁ = 0.576 has κ = K₁ > 1/2. The theorem asks for a rate ≥ 0.576. The rate is 1.064. K = 1/3: neither (a) nor (b).

4.3 **Theorem 2 [PROVED].** *Let Z have a regular future cone y = V, v > V: r, ∂_vr > 0, and a have positive or finite limits there, uniformly on compact sets of v, and let a₊ be the mean of a along it per unit of log r. If a₊ < κ, then 𝒟K < 0 at labels v > V with (V−y)/(v−V) small.*
*Proof.* Let ζ = v−V, η = V−y, and let ρ < 1 be the factor of the labels in one period.
- *∂_yK → 0.* ∂_yK = aν/r with ν = −∂_yr ≥ 0. Scaling gives ν(ρη,ρζ) = ρ^eν(η,ζ). Since ∂_vlog ν = a∂_vr/r and r scales by ρ^{1+e}, ν(ρη,ζ) = ρ^{e−(1+e)a₊+o(1)}ν(η,ζ). The exponent is (κ−a₊)/(1−κ) > 0. So ν → 0 as η → 0 at fixed ζ.
- *∂_vK is negative in the mean.* K(V,ρζ) = K(V,ζ) + e·log(1/ρ). So the integral of ∂_vK over one log-period of ζ is −e·log(1/ρ) < 0. So ∂_vK ≤ −e/ζ at some ζ.
- Add both at small η. ∎
- 4.3.1 *Case a₊ = κ* occurs for self-similar exteriors (a = k² on both cones). Then ν has a finite limit and the lemma gives nothing. No smooth self-similar solution is naked, so no case is lost there.
- 4.3.2 *Values* (THIRD.md, SECOND.md): a₊ = 1.5e−6, 1.0e−3, 5.1e−3 for solutions 1, 2, 3, against κ = 0.386, 0.661, 0.768. a₊ < κ for every naked Z is not proved. It is needed only if κ ≤ 1/2.
- 4.3.3 For solutions 1 to 3 the condition (b) holds also inside C (SHARP2.md 4.2). Theorem 2 gives it for unknown naked solutions.

4.4 **Other candidates.**

| candidate | result |
|---|---|
| 2m/r on the data cone | increasing in s there, for fixed ∂_vr (exact). On later cones it is not comparable at fixed labels. K contains this information |
| Bondi mass | Z is not asymptotically flat. No identity at O |
| 1991 trapped-surface criterion | one-sided: it gives trapping when the perturbation has size one. It gives no lower bound for growth of a small one |
| virial identity from the scaling field | the scaling field gives E_tr and ∂_TZ, so it only fixes the part that must be removed |
| source identity (3.2) | exact, but the sign of ⟨ℓ,𝒮⟩ is not controlled. ⟨h,𝒮⟩ > 0 is false in general (AMPLITUDE_CONE.md 1.11) |
| ordering of K at labels | **the only one that gives a lower bound of the correct size e^{κT}** |

4.5 **Does (E_lin) follow on an echoing solution from periodicity? Not proved.** K̇_y = ∂_s(aν/r) contains the scattering term h_u = aνθ/r along rays, which has no sign (LOGCONVEX.md 3.1 has the same term). Periodicity turns the integral over all earlier cones into a geometric series of one period, but it does not give a sign to one period. This is the first failing step.

## 5. Numerical test

5.1 **Coefficients** (`proj.py`; linear flow on polynomials in x, 16 phases; modes normalized to sup norm 1 on the interior; min and max of abs(c) over the phases).

| solution | rate | min, max at first resolution | min, max at second resolution | one sign of c | one sign of ⟨ℓ,𝒮⟩ |
|---|---|---|---|---|---|
| 1 (48, 72 nodes) | **2.6741** | 2.118, 5.037 | 2.115, 5.050 | yes | yes |
| 2 (72, 104 nodes) | **2.8774** | 3.927, 9.092 | 3.919, 8.823 | yes | yes |
| | 1.7614 | 0.043, 6.327 | 0.043, 6.378 | **no** | no |
| | 1.1129 | 0.678, 6.119 | 0.695, 6.105 | yes | no |
| 3 (96, 128 nodes) | **3.0929** | 6.231, 12.57 | 6.230, 13.61 | yes | yes |
| | 2.190 | 1.972, 19.37 | 2.032, 19.52 | **no** | no |
| | 1.680 | 0.295, 18.41 | 0.091, 18.46 | yes | no |
| | 1.127 | 0.159, 4.07 | 0.033, 4.05 | yes | no |

- The identity mean ⟨ℓ,𝒮⟩ = λ·mean c holds to 1e−4 or better for the rows with rate above 1 at the finer resolution, except the last row (3e−3).
- The minima 0.091 and 0.033 are not converged. They are between two zeros or near a zero.
- *Not usable:* the rows for the shift (solutions 2, 3) and for the mode 0.71 of solution 3. The polynomial method has false modes near these rates (THIRD.md 2.4.2).

5.2 **Direct derivative at Z** (`zline.py`; reference code `refcode/ref.py` with a first Taylor coefficient in s; data = Z on one cone, continued beyond C by its analytic series to x = 1.15).
- Solution 1, 801 and 1601 rays: K̇_c(V−y)^{λ/(1−κ)} with λ = 2.674 oscillates between about 10 and 30 over six half-periods, with no sign change, while K̇_c grows from 10² to 10¹⁴. The two grids agree to 1 % up to V−y = 2e−3 at common points.
- Smallest value of K̇/(2(e^K−1)):

| solution, phase | rays | all labels | v > V |
|---|---|---|---|
| 1, 0 | 801 / 1601 | 1.0016 / 1.0012 | 1.87 / 1.83 |
| 1, 0.25 | 801 / 1601 | 1.0027 / 1.0016 | 2.43 / 2.30 |
| 1, 0.5 | 801 / 1601 | 1.0018 / 1.0014 | 2.50 / 2.38 |
| 1, 0.75 | 801 / 1601 | 1.0019 / 1.0015 | 1.94 / 1.88 |
| 2, 0 | 3201 | 1.0013 | 2.92 |
| 2, 0.5 | 1601 / 3201 | 1.0028 / 1.0016 | 3.08 / 2.96 |
| 3, 0.5 | 1601 / 3201 | 1.0013 / 1.0013 | 2.95 / 2.79 |

- The values near 1 occur at y → 0. The limit there is the first-cone inequality. Near O the ratio is very large.
- *Range.* Solutions 2 and 3 are left early (V−y ≈ 0.3 and 0.6), because the amplitude was not tuned. These rows test about one half-period or less.
- *Unresolved runs, not used:* solution 2, phase 0, 1601 rays (constraint error 0.77, wrong sign near the breakdown); solution 3, phase 0, both grids.
- The minima include the cones after the run has left Z.

5.3 **Which side traps** (`sides.py`, 801 and 1601 rays, three classes). For solutions 1, 2, 3, phases 0 and 0.5, ε = 0.1, 0.03, 0.01, 0.003, 0.001: (1+ε)h has a verified trapped sphere, (1−ε)h disperses. Exception: solution 3, phase 0, 801 rays is unresolved.

5.4 **𝒟K outside C** (`ext_order.py`, solution 1, V−y = 0.013 to 0.10, two grids). (V−y)𝒟K = −1.8 to −2.3 at (v−V)/(V−y) = 0.1, −1.3 to −1.5 at 0.3, −0.50 to −0.59 at 1, and −0.064 at 8. It is negative at every sampled label outside C. (V−y)∂_yK falls from 0.5 to below 1e−3, as in the proof of Theorem 2. For solutions 2 and 3 negative values also occur (−1.9 and −0.9 at 0.1), with less range.

## 6. Negative controls

6.1 **K = 1/3.** κ = 1/3 < 1/2, and with a = V−y, b = V−v, (V−y)𝒟K = a(3a+b)/((a+3b)(a+b)) (SHARP2.md 4.3). For b < 0 the regular region is a+3b > 0. There all factors are positive. **So 𝒟K > 0 up to the first trapped spheres [PROVED].** (a) and (b) both fail, and a pure shift with V̇ < 0 raises K everywhere.
- *Does (1+ε)·data return? Yes* [NUMERICAL, `control2.py`]. K_c + ½log(V(s)−y) tends to a constant for all five s:

| s | 0.95 | 0.98 | 1 | 1.02 | 1.05 |
|---|---|---|---|---|---|
| V(s), 801 rays | 1.0067278 | 1.0027023 | 1.0000025 | 0.9972919 | 0.9932061 |
| V(s), 1601 rays | 1.0067277 | 1.0027022 | 1.0000027 | 0.9972917 | 0.9932061 |
| constant at V−y = 3e−4 | −1.4096 | −1.3915 | −1.3800 | −1.3688 | −1.3527 |

 So V̇ = −0.135. The derivative code gives K̇_c(V−y) → 0.0677 = −V̇/2, as in (4.1) with e = ½. The ordering holds with a growing margin (ratio 8.4 at V−y = 3e−4), only because of the shift. In the linear problem, A − αE_tr decays (`control.py`).
- **Where nakedness is used:** in Theorem 2 only, in the statement that ∂_vr > 0 has a limit on y = V, v > V. At K = 1/3 this fails, because K → ∞ at a trapped sphere and ∂_yK is large there. For κ > 1/2 nakedness is not used at all. This agrees with the trapped states K₁, K₂, …, which also have growing modes.

6.2 **Sigma model [PROVED].** With 2α the coupling of PARITY.md Section 5, r·r_uv + r_ur_v = −(Ω²/4)(1 − 2α sin²F). So
 ∂_ulog r_v = −(abs(r_u)/r)·b, b = (1 − 2α sin²F)/A − 1, A = 1−2m/r.
 A smooth self-similar solution has F = π/2 and A = 1−2α on C. So b = 0 on C, and κ = 0. `control.py` finds abs(b) < 1e−9 for n = 0 (α = 0.03), n = 1, 2 (α = 0.05), all naked.
- **First step that fails:** the lower bound e^{κT}. K stays bounded at O, so (E_lin) asks only for K̇ ≥ const. A pure shift with bounded K̇ satisfies this. There is also no reason for (E_lin), because s·F is not a symmetry of the free equation: the term sin(2F)/r² is not linear.
- For the scalar field κ > 0 for every smooth Z that is not flat, since a_C ≥ 0 and a_C ≡ 0 gives zero mass inside C. **So κ > 0 is a scalar-field fact that a proof can use.** It is the reason for K → ∞ at singular points, which is false in the sigma model.
- K = 1/3 also has κ > 0. So κ > 0 alone is not sufficient. The sigma model is excluded by κ, and K = 1/3 by the exterior.

## 7. Strongest theorem, first unproved line, and consequence

7.1 **Theorem 3 [CONDITIONAL on (E_lin) at Z; inputs EE Lemma 2.1, Theorems 4 and 5].** *Let Z be smooth, echoing, naked, and let κ > 1/2 or a₊ < κ. If (E_lin) holds at Z, then Z has a growing mode besides E_tr with rate at least κ. So the smooth data whose rescaled interior converges to Z are meager.*

7.2 **First unproved line:** "K̇ ≥ c₀(e^K−1) along the orbit of Z near O." For κ > 1/2 it can be replaced by the weaker "K̇_c is not O((V−y)^{−1})".
- *What must be true for it:* the scattering term does not cancel the direct mass response over one period.
- *What it implies:* at Z it is nearly the conclusion itself. If the fastest mode has c ≠ 0, (E_lin) near O is equivalent to: the K-response of this mode is positive at all labels. If N = 0, (E_lin) is false. So (E_lin) at Z must fail for a counterexample, and it cannot be proved by an argument that ignores the exterior or κ > 1/2.
- *Second gap:* a₊ < κ, for κ ≤ 1/2 only.

7.3 **Smooth generic censorship.** With (E_lin) at every naked echoing solution, the case "one echoing limit, N = 0" of GROWTH_B.md Theorem 3 (2b) is removed, given 7.1. The following stay open, so **smooth generic weak censorship does not follow**:
- limit sets without compactness or gap (2a);
- compact limit sets that are not one orbit: a non-decaying amplitude direction on each periodic orbit does not give a dominated growing direction (D);
- entropy at least the growth rate (2c).

7.4 **Next steps, best first.**
- 7.4.1 κ > 1/2: look for *any* smooth perturbation with K̇_c ≠ O((V−y)^{−1}). The amplitude is only one choice, and no sign is needed. Any such perturbation proves N ≥ 1.
- 7.4.2 κ ≤ 1/2: only solution 1 is known. A classification or exclusion of other naked solutions with κ ≤ 1/2 would make Theorem 2 unnecessary.
- 7.4.3 A certified sign of ⟨ℓ,𝒮⟩ for the fastest mode of solutions 2 and 3. This gives nothing beyond an enclosure of one mode.

## 8. Not checked
1. No second reader. Check first: Lemma 1 step 3 (labels outside the collar, and the splitting when m is near 1−κ), then the scaling of ν in Theorem 2.
2. The limit pattern K* is used with C¹ convergence in the labels. This follows from smoothness of the label map; I did not write it in detail.
3. Theorem 2 assumes uniform limits at the future cone. For solutions 1 to 3 this is numerical.
4. In 5.2 the data beyond x = 1.15 are absent, so labels with v > 1.15V are not tested.
5. arXiv:2612.15843 was read only at the passages found by search. arXiv:2508.07655 was read through a tool summary.

## 9. Files (`amplitude/`)
`proj.py` (5.1; logs `proj1.log` to `proj3.log`; run with `../.venv/bin/python`). The others run after `. ../refcode/env.sh` with `$PY`: `zline.py` (5.2; `zl1.log`, `zl1_801.log`, `zl2.log`, `zl3.log`, `zl*.npz` are written by the script and were deleted, 359 MB), `ext_order.py` (5.4; `ext.log`; run `zline.py` first), `sides.py` (5.3; `sides.log`), `control.py` (6.1 linear part, 6.2; `control.log`), `control2.py` (6.1; `control2.log`).

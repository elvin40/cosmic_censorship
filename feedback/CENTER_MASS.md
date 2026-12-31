# Hawking mass on the outgoing light cones of the central worldline (2026-12-31)

One author (AI), no second reader. Scripts and logs: `center_mass/`.
Levels: **PROVED** (argument here, not refereed); **NUMERICAL** (n = Fourier points on the full circle of polar angles); **CITED**; **CONDITIONAL**; **OPEN**; **REFUTED**.
[SI] = SHEAR_INEQUALITY, [ST] = STRAIN_TRAP, [C] = CENTER, [H] = HIDDEN, [BC] = BOTH_CONES, [SN] = STABLE_NAKED, RSR = arXiv:1912.08478.
Notation: O singular vertex, P its past, N its past cone, p a point of the central worldline, C_p its future light cone, L the affine generator of C_p (parameter s, unit normalization at p), 𝒟² = area density per unit solid angle at p, θ and σ = expansion and shear of C_p, L̲ the ingoing null normal, g(L,L̲) = −2, θ̲ its expansion, ζ = torsion, m = Hawking mass, r = area radius, μ = 2m/r = 1+(1/16π)∮θθ̲ dA.

## 0. Results

**The idea is REFUTED in the proposed form.** The monotone mass exists and uses the center, but it does not lead to a trapped section of C_p.

| no. | statement | level |
|---|---|---|
| 0.1 | Uniformly expanding foliations of C_p exist from the vertex to the first zero of θ, for each positive weight f on the sphere of directions. m is nondecreasing on them where θ̲ ≤ 0. The missing part is the sign of θ̲, not the foliation | PROVED (1) |
| 0.2 | μ satisfies a linear equation (2.2). **μ = 2m/r is not monotone.** It can reach 1 with θ > 0 only if the torsion term is at least ½, that is ∮\|ζ\|² ≥ 4π. Shear of any finite size makes μ saturate below 1 | PROVED (2) |
| 0.3 | **If the spacetime has an axis and p is on it, no section of C_p is outer trapped, also when O is hidden.** The two polar generators have σ = 0, so θ = 2/s > 0 for ever. In Kasner (−1,2,2)/3 this holds for every point p | PROVED (3) |
| 0.4 | In Kasner and in g_ε (hidden) the monotone foliation ends at μ of about 0.1 to 0.5. Other sections of the same cone have μ > 1 and are not trapped | NUMERICAL (4) |
| 0.5 | Nonflat ⇒ ∫\|σ\|² ≥ c > 0 on C_p∩P, in each class with uniform bounds. No explicit c. The balance law does not give one, and RSR shows that c must depend on the class | PROVED for the class statement (5) |
| 0.6 | A smooth control: the SU(2) sigma model has a smooth regular center, smooth N, monotone mass, μ > 0 on N, and is visible. μ falls to 0 on the future cone for one coupling | from [BC] 4 and [SN] (6) |

**Plain meaning.** We sent out a light cone from a point at the center and weighed what it contains. The mass does grow, and this uses the center. But mass divided by radius can stop growing below the value for trapping. In the known covered examples the light along the axis of this cone never turns back. So this cone cannot show that the point is covered.

**Implication:** the center gives a sign-definite inequality, but for the wrong family of cones. The covering spheres of the known vertices lie on cones that start from bent sections of N, not on cones that start at the center. **Verdict: bad for this route; neutral for censorship.**

**One line: does not close; removes no assumed lemma and does not weaken M4.**

## 1. Question 1: which monotonicity theorem, which foliation

**1.1 Sources.**
- Roesch, [1609.02875](https://arxiv.org/abs/1609.02875) (source read). His ρ = 𝒦−¼⟨H,H⟩+∇·τ, m(Σ) = ½((1/4π)∫ρ^{2/3})^{3/2}. Theorem 1 gives dm/ds with the factor ¼⟨H,H⟩−Δlog|ρ|^{1/3} in front of |χ̂⁻|². His condition (P): "ρ > 0, ¼⟨H,H⟩ ≥ Δ log ρ^{1/3}". Theorem 2: "Then **given the existence of a (P)-foliation** {Σ_s} we have m(0) ≤ lim m(Σ_s)". Existence is a hypothesis. He shows it for perturbations of spherically symmetric exteriors.
- The same paper on Sauter: "Sauter showed the existence of flows on past null cones that render E_H non-decreasing"; "In Minkowski spacetime if Σ is chosen to be any cross-section of the null cone of a point, work of Sauter (Section 4.5) shows that E_H(Σ) = 0".
- Survey [1806.09675](https://arxiv.org/abs/1806.09675) (source read in part): "Sauter identified two different flows, namely a 'uniformly area expanding flow', and a 'constant mass aspect flow', both yielding a non-decreasing Hawking Energy"; "the needed asymptotic roundness does not necessarily develop".
- Sauter's thesis was not found in full text. The formula below is therefore derived here.

**1.2 Proposition 1 [PROVED].** *Let f > 0 be smooth on the sphere of directions at p. Put S_R = {𝒟 = R f}. (i) S_R is a smooth section for 0 < R < R_f = inf_ω 𝒟(s_*(ω),ω)/f(ω), where s_\* is the first zero of θ or the end of the generator, provided the generators do not cross. (ii) With τ = 2 log R, so that θ_τ = 1,*
 (1.1) **dm/dτ = (r/32π)∮(−θ̲|σ|²+2|ζ|²)dA,**
*all quantities for the generator ∂_τ. So m is nondecreasing where θ̲ ≤ 0. (iii) m → 0 for R → 0, for every f.*

*Proof.* (i) 𝒟 increases on each generator while θ > 0. So the section is given by the implicit function theorem; no equation on the sphere must be solved. (ii) Raychaudhuri: ∂_τθ = κθ−½θ²−|σ|². Cross-focusing in vacuum: ∂_τθ̲ = −κθ̲−θθ̲−2K+2div ζ+2|ζ|². The κ terms cancel in ∂_τ(θθ̲). With θ constant on each section the term with div ζ integrates to 0, and Gauss–Bonnet gives −8πθ, which cancels against the derivative of r. (iii) On the flat cone σ = 0 and the curvature is 0, so K = −¼θθ̲ and μ = 0 for each section. The corrections vanish for R → 0. ∎

**1.3 The exact gap.** The foliation exists by an explicit formula. What is not known is
> **(G)** *θ̲ ≤ 0 on S_R, or the weaker ∮(−θ̲|σ|²+2|ζ|²) ≥ 0, up to N and beyond.*

(G) holds near p for f = 1. Later θ̲ contains the second derivatives of the section and can become positive. *This occurs:* in g_ε with ε = 2, f = 1, the maximum of θ̲r/2 is −0.607 at R = 0.190, −0.012 at R = 0.193, and +1.47 at R = 0.195, before the foliation ends (n = 256 and 512 agree to 1 % or better, except near the zero, where they agree to 0.001). In Kasner and for ε = 0.3, 1 it stays negative as far as computed (99.7 % of R_f).
- In the constant mass aspect foliation the term with |σ|² also has the factor θ̲, and the lapse solves an elliptic equation on each section. I found no global existence theorem for it on a cone with large shear. In Roesch's version (G) is replaced by (P), which contains two derivatives of a curvature quantity.
- A quantity without (G): W = 8πs+∮θ̲dA on affine sections, W′ = 2∮|ζ|² ≥ 0 (MONOTONE_VACUUM Theorem 4, time reversed). It contains the ingoing expansion only. It gives no sign of θ.

## 2. Questions 2 and 4: growth of 2m/r

**2.1** Put
 (2.1) S = ∮|θθ̲||σ|²/∮|θθ̲| (weighted mean of the shear, in units θ = 1), Z = (1/8π)∮|ζ|².

> **Proposition 2 [PROVED].** *While θ > 0 and θ̲ ≤ 0 on S_R:*
>  (2.2) **dμ/dτ = −½μ+S(1−μ)+Z.**
> *(i) If S ≥ S₁ then lim inf μ ≥ S₁/(S₁+½), and μ ≥ (S₁/(S₁+½))(1−e^{−(S₁+½)Δτ}) after a time Δτ. (ii) If S ≤ S₀ and Z ≤ Z₀ < ½ then μ < 1 always and lim inf(1−μ) ≥ (½−Z₀)/(½+S₀). (iii) If μ first reaches 1 while S stays bounded, then ∮|ζ|² ≥ 4π there.*

*Proof.* μ = 2m/r and dr/dτ = r/2 give (2.2) from (1.1). For y = 1−μ: y′ = ½−Z−(½+S)y. Compare with constant coefficients. At the first zero of y, y′ ≤ 0, so Z ≥ ½. ∎

- **This answers question 2:** (i) is the lower bound on the growth, with explicit constants.
- **It also answers question 4: saturation is the normal case.** If S is constant and Z = 0, the limit is μ\* = 2S/(1+2S) < 1 for every finite S. In affine length this is 𝒟 = s^a, a = 1/(1+2S), and ½|σ|²s² = a(1−a) ≤ ¼. So it is the subcritical power law of [ST] 3.2. Every value of μ\* in [0,1) is a possible end value for the mass inequality.
- **μ = 1 is not trapping.** μ is a mean over the section. μ ≥ 1 needs θθ̲ ≥ 0 at some point only. An outer trapped section with θ̲ < 0 has μ > 1, and the converse is false (Section 4).
- The sign of θ on C_p is decided by Raychaudhuri on each generator separately. The mass gives no bound for a single generator.

**2.2 The naked scenario on C_p.** By homothety, C_p far from p is, after rescaling, near the future cone of O, if that cone is regular. There (3.1) of [ST] gives mean ½|σ|²s² ≤ ¼. This is compatible with (2.2) and with a positive mass flux at every scale. So growth of m with no end, m ~ r, and visibility do not contradict each other.

## 3. The first failing line

> **Proposition 3 [PROVED].** *Let g be axisymmetric near C_p, with p on the axis. Then every section Σ of C_p has θ > 0 at its two points on the polar generators, as long as these exist. So Σ is not outer trapped, and C_p contains no marginally outer trapped section.*

*Proof.* The rotations fix p and the two null directions along the axis. So they fix each point of the two polar generators and rotate the tangent plane of the section there. A trace-free symmetric tensor on a plane that is invariant under rotations is 0. So σ = 0, θ′ = −½θ², θ = 2/s. For another section θ is the same up to a positive factor. ∎

- All known nonflat homothetic vertices with an axis are hidden ([H]). So "hidden ⇒ C_p has a trapped section" is false for each of them, and no proof along C_p can include them.
- *Kasner (−1,2,2)/3:* space translations and the homothety map each point to each other point. So **no future light cone of any point contains an outer trapped section**, although trapped spheres enclose O at every scale. On the polar ray s has the finite end value ½ in the units of Section 4: the ray ends at the singular set with θ > 0.
- *Relation to [SI] (I).* S_p = C_p∩N is a section of N, and C_p outside N is its outgoing cone. By Proposition 3, (I) fails on S_p at the poles. [SI] 1.1 already notes that (I) needs a section with 𝒟′ < 0 at the poles, made by a bent section of N. Such a section is not of the form C_p∩N.
- *Not covered:* p off the axis in g_ε, and vertices without an axis. There a generator with σ = 0 for ever is exceptional. But a proof must be uniform (ledger 1.3), and it must contain the vertices with an axis.

**First failing line:**
> *"m nondecreasing and 2m/r bounded below at N ⇒ C_p contains a marginally trapped section in the exterior."* False for Kasner and every g_ε (hidden), and false in the smooth visible control of Section 6.

## 4. Kasner and g_ε, computed [NUMERICAL]

Metric g_ε of [H] in coordinates (η,ρ,z,φ), Kasner is ε = 0, p = (η = 1, ρ = 0, z = 0), future = decreasing η. Rays by an 8th-order integrator at tolerance 10⁻¹², sections by Fourier derivatives (`cone.py`, `run.py`), n = 128 and 256.

**4.1 Foliation f = 1**, R relative to the smallest maximum of 𝒟 on the grid (0.188 in Kasner):

| R/R_f | share of rays still inside N | μ: ε = 0 | 0.3 | 1 | 2 |
|---|---|---|---|---|---|
| 0.2 | 1 | 1.7·10⁻⁶ | 1.9·10⁻⁶ | 3.6·10⁻⁶ | 1.1·10⁻⁵ |
| 0.5 | 1 | 0.00017 | 0.00019 | 0.00035 | 0.0012 |
| 0.8 | 0.7 (ε = 2: 0.5) | 0.0046 | 0.0050 | 0.0096 | 0.037 |
| 0.9 | 0.34 (0.28) | 0.016 | 0.017 | 0.033 | 0.134 |
| 0.97 | 0.17 (0) | 0.052 | 0.057 | 0.102 | 0.38 |
| 0.997 | 0.06 | 0.123 | 0.131 | 0.205 | (G) fails |

- For ε ≤ 1 the values agree at n = 128 and 256 within 1 %. For ε = 2, R_f depends on n (0.2005, 0.2027, 0.2047 for n = 128, 256, 512). At fixed R = 0.190 and 0.193, μ = 0.30257 and 0.38630 for all three n.
- The foliation ends when the first ray (near the equator) has θ = 0. At the poles θ is still 2/s. **So the monotone mass stops far below μ = 1 in hidden solutions.**

**4.2 Section C_p∩N:**

| ε | μ | min and max of θr/2 | max of θ̲r/2 |
|---|---|---|---|
| 0 | 0.18514 | 0.16, 1.16 | −0.68 |
| 0.3 | 0.19437 | 0.16, 1.17 | −0.68 |
| 1 | 0.26979 | 0.15, 1.17 | −0.68 |
| 2 | 0.42137 | 0.15, 1.19 | −0.66 |

μ is the same at n = 128 and 256 within 10⁻⁵. The minimum of θ is at the equator. N is untrapped on this section. (The cut t = const of N in Kasner is another section, with 0.6535 [C].)

**4.3 Slices η = const of C_p:** Kasner: μ = 0.0139, 0.380, 1.95, 12.2 at η = 0.7, 0.5, 0.4, 0.3. At η = 0.4, θr/2 lies between −3.48 and +0.53, and θ̲ < 0. **So μ > 1 on a section that is not trapped.** For ε = 1, η = 0.4: μ = 1.008, θr/2 between −0.35 and +0.53. For smaller η rays cross in the twisted cases, and those rows of the logs have no meaning.
- At smaller η in Kasner the logs show θ < 0 at every grid ray. This is not a trapped section: the grid has no point at the pole. `t1.log` (1024 points) shows the transition region shrinking to the pole.

## 5. Question 3: lower bound on the shear of C_p inside N

**5.1 Proposition 4 [PROVED, class statement].** *Take homothetic or echoing vacuum vertices with uniform C^k bounds on a fixed neighborhood of P∪N (k as in [BC] Theorem 1), with invariant central worldline, C_p regular up to its complete intersection with N, uniformly, scale fixed at p, and period in a fixed interval. There is c > 0 with ∫_{C_p∩P}|σ|² ≥ c for all nonflat members.*

*Proof.* Otherwise a sequence of nonflat members has a limit with σ = 0 on C_p∩P. So C_p∩P is a flat cone, and by uniqueness for the characteristic problem the region between C_p and N is flat. This region contains all points of P close to O, since C_p meets every generator of N. By the scaling map all of P is flat. Then members of the sequence are near flat, so flat by [BC] Theorem 1 (iii), used as in [ST] Corollary 2. Contradiction. ∎
- With (G) this gives μ ≥ c′ > 0 at N, by (1.1), with θ̲ bounded away from 0 in the class.
- **No explicit constant.** The balance law bounds the supremum of a sum that contains H, the lapse gradient, and all components of k, in a foliation by spacelike slices ([ST] 1.2). It gives no lower bound for the mean of |σ|² on one null cone. *Size in Kasner:* the strain is 3 ([C]), and μ is still 0.014 on the slice η = 0.7 of C_p, where 0.28 of the rays are inside N.
- **RSR shows that c must depend on the class:** μ on N is of size ε² there, for every small ε. So "nonflat, homothetic, regular center" without a quantitative bound on the smoothness gives no definite number.

**5.2 A pointwise remark [PROVED].** In affine length σ′ = −θσ−α. So if |σ| = M at N on a generator and |α| ≤ A on it inside N, with M/A < s_N, then ∫|σ|²ds ≥ M³/(3A) on that generator. With the shear gap of [SI] Theorem 1 (a supremum, small data, the section and normalization stated there), small mass flux inside N requires large α just inside N. This agrees with [SI] 7.2. It is a statement about regularity, and it does not exclude anything.

## 6. Controls

**6.1 RSR with interior (naked).**

| step | in RSR |
|---|---|
| foliation and (1.1) | no obstruction seen: (1.1) needs σ, ζ in L² and a sign of θ̲, not C² regularity |
| μ on N | between ε²/C and Cε² (CITED in [SI] 3) |
| layer outside N | shear ~ε^{−1}, width e^{−1/(Cε)}: contribution to (2.2) exponentially small |
| outside | shear ~ε. If the torsion is also O(ε) there [not checked], S+Z = O(ε²), and (2.2) saturates at μ\* = O(ε²) |

**The hypothesis that lets them escape is only in step 3:** the metric is not C² across N, so the curvature energy of the balance law is not known to be finite ([ST] 1.2 item 4), and Proposition 4 does not apply uniformly. Steps 1, 2, and 4 do not use smoothness, so they cannot separate RSR from smooth vertices.

**6.2 Smooth visible control: SU(2) sigma model** (values from [BC] Section 4, [SN] 3.3). Homothetic, regular center, smooth across N, energy condition satisfied, so m is nondecreasing on C_p while untrapped. μ = 2α on N. At α = 0.0418279: μ = 0.084 on N, at most 0.206 in the exterior, and **0 on the future cone**, which is smooth. So 2m/r rises and then falls to 0, and O is visible. A positive lower bound of μ at N therefore does not imply hiding by the mass argument. The only step that uses vacuum is step 3, and it gives only such a lower bound.

**6.3 Untrapped formal exteriors of [SI] 6.** They have no center, so no C_p. Their limits have μ = 0 on N. By 5.1 they are not limits of uniformly regular vertices. This repeats [SI] 7.2 and adds no constant.

## 7. Conclusion

**7.1** *Refuted as a route.* The center enters with a sign: m(p) = 0, m′ ≥ 0, and 𝒟−s𝒟′ ≥ 0, so θ ≤ 2/s on C_p. But
1. the needed outcome (a trapped section of C_p) does not occur in the known hidden vertices with an axis (Proposition 3);
2. the ratio 2m/r saturates below 1 unless ∮|ζ|² ≥ 4π or a generator already has θ → 0 (Proposition 2);
3. the lower bound at N exists only with a constant that depends on a smoothness class (Proposition 4).

**7.2 Conditional form.** *Given (I) of [SI] for S_p = C_p∩N, O is hidden.* The mass plays no part in it, and by Proposition 3 the hypothesis is false whenever there is an axis through p. So it has no use.

**7.3 What would be needed instead.** An inequality for the outgoing cones of **bent** sections of N that knows the center. These cones do not close at a regular vertex inside P in general, so the starting value m = 0 is lost. This is the same missing statement as [SI] 8.2.

**7.4 Echoing vertices.** Propositions 1, 2, and 3 concern one cone and use no homothety, so they hold without change (Proposition 3 needs the axis). Proposition 4 includes the echoing case. Only the identification of all C_p with one cone changes: they form a one-parameter family, periodic up to scale. So a positive result would have extended to echoing vertices, and the refutation also extends.

## 8. Three places where an error is most likely

| place | check | result |
|---|---|---|
| (1.1): sign of θ̲ term, sign in the change of ζ under rescaling | dμ/dτ by difference quotient against (2.2) on g_ε, ε = 0, 1, 2, at R/R_f = 0.5, 0.8, 0.95 (`t1.py`). A first version had the wrong sign in the change of ζ; this check found it | differences fall when the step is reduced (0.02 → 0.005). At n = 128 they are 0.02 % to 0.4 % at the smaller step |
| Proposition 3 against the numerics (rays near the pole do focus) | θs/2 near the pole with 1024 points | 1.0000 at the first ray for η = 0.5 and 0.3. For η ≤ 0.1 the first ray is already outside the unfocused region, which shrinks to the pole. The exact polar ray is by proof only |
| μ and the position of N | Kasner: N meets the equator of C_p at η = ½ exactly (computed 0.5007 at the first grid ray); small-cone law 90m/(R⁵\|E\|²) → 1 with \|E\|² = 24 at p | 1.28, 1.68, 3.15 at R = 0.02, 0.04, 0.08: compatible with the limit 1 and a linear correction, not a sharp test. The deviation has the opposite sign on past cones [C], as expected |

## 9. Prior work
31 December 2026: two web searches (Sauter's foliations; Hawking mass on vertex cones with self-similar vacuum), two GitHub repository searches (0 results; one repository already listed in CONE_HIDDEN), one Zenodo search (titles only, none on this subject), sources of 1609.02875 and 1806.09675 read in part, 1506.01545 searched for the word "monotonicity" only. Not found: a use of the mass on vertex cones for hiding, (2.2) as a saturation statement, Proposition 3. Both are short consequences of standard equations. **No claim of novelty.**

## 10. Files (`center_mass/`, run inside with `../.venv/bin/python`)
`cone.py` (rays, sections, masses, N), `run.py n ε…` (Section 4; `run128.log`, `run256.log`, `run.jsonl`), `t1.py` (checks of Section 8), `t2.py` (sign of θ̲ for ε = 2). In `run*.log` the column S has a large contribution from rays with θ near 0; it has a meaning only for the rows "D=R".

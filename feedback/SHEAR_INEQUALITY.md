# The shear inequality (I) for homothetic vacuum vertices (2026-12-31)

One author (AI), no second reader. Scripts and logs: `shear_inequality/`.
Levels: **PROVED** (argument here, not refereed); **SYMBOLIC**; **NUMERICAL** (n = Gauss–Legendre points in cos θ); **FORMAL** (power series, no convergence); **CITED**; **OPEN**; **REFUTED**.
[CH] = CONE_HIDDEN, [H] = HIDDEN, [FS] = FAMILY_SPHERES, [Fam] = FAMILY, [Vac] = VACUUM, [E] = EXTERIOR, [VV] = VACUUM_VERTEX, [BC] = BOTH_CONES, [Red] = FULL_WCC_REDUCTION, RSR = arXiv:1912.08478, SR = arXiv:2204.09891. Notation of [CH]: g(K,L) = 2, g(L,L̲) = −2, h = tf ½L_Yγ, 𝒟² = area density, s affine on outgoing cones, ′ = d/ds.

## 0. Results

**(I) is OPEN. The proposed route (smooth N quantizes an exponent, so the shear is large, so (I)) is refuted.**

| no. | statement | level |
|---|---|---|
| 0.1 | (I) for one section of N implies hidden, **without** a closed embedded sphere and without a condition on θ̲ | PROVED (1.2) |
| 0.2 | (I) is almost a restatement of "hidden": the converse holds if the outgoing cone of the trapped sphere extends back regularly to N | PROVED (1.3) |
| 0.3 | (C1): (I) holds on Kasner (−1,2,2)/3, on g_ε (ε = 0.3, 1, 2), and on g₂, on one common section of N | NUMERICAL at 10 generators each (2) |
| 0.4 | (C2): for RSR the left side is O(ε^{2−δ}), the right side is 1+O(ε^{1−δ}). The step that fails is "α bounded at N": it needs the **metric** C² across N | sizes CITED; conclusion OUTLINE (3) |
| 0.5 | **No quantization.** Smooth N forces the coefficient of the non-smooth term to vanish; it does not force the exponent to be an integer. The exact family F(ε,c) has a metric analytic across N and a continuously varying blueshift rate | PROVED (4.2, 4.3) |
| 0.6 | Integer exponent k ≥ 1 would require a weighted mean blueshift rate k/(k+1) ≥ ½. So near flat data only "coefficient zero" is possible | PROVED (4.1) |
| 0.7 | The equation (1.2) of [CH] holds for general drift plus rotation on a nonround section | 15-digit off-shell check (4.1) |
| 0.8 | **Gap raised from 1.098 to 1.184** by the correct spin-2 estimate | PROVED (5) |
| 0.9 | **No argument that uses N alone can raise the gap above 3/√2 = 2.121** | FORMAL (5.3) |
| 0.10 | **(I) without the center is false:** formal exteriors, smooth at N, with nonzero drift, whose limits are untrapped, at sup\|χ̂\| = 2.441 and 2.310 | formal series to all orders: FORMAL; untrapped up to r = 10⁴ (first also 10⁶ in [CH]): NUMERICAL (6) |

**Plain meaning.** We wanted to show that a perfectly smooth light cone forces enough shear to cover the singular point. It forces some shear, and we now have a better lower bound. But there are smooth outer regions (built as formal series) where the forced shear is present and light still escapes. So the smooth cone alone cannot decide. The regular center must supply the rest, and we have no inequality that does this.

**Implication:** the missing inequality cannot come from the light cone; it must use the center for strong fields. **Verdict: bad for the proposed route; good for precision; neutral for censorship.**

## 1. Precise statement and the implication

**1.1 (I).** Let g be nonflat, homothetic, vacuum, C^∞ on a neighborhood of P∪N, with regular center. *There is a section S₀ of N such that every generator of its outgoing cone has a parameter s₁(ω), before the first focal point, with ∫₀^{s₁}½|χ̂|²𝒟 ds > 𝒟′(0).* One section is enough: its images under the homothety give the family.
- The version "a family of cones in the exterior", with a start sphere outside N, is trivially equivalent to "hidden": start at a trapped sphere, s₁ → 0. So the start on N is part of the statement.
- On an axis generator χ̂ = 0. So in the axisymmetric case S₀ must have 𝒟′(0) < 0 at both poles ([E] Theorem 2). This is always possible: for a section moved by f, 𝒟′(0) contains −Δf, and f can be chosen with Δf large at the poles.

**1.2 Proposition 1 [PROVED].** *Let (M,g) be a development as in [Red] Section 3 that contains, isometrically, a compact ball Ω₀ with ∂Ω₀ = S₀ ⊂ N, and the outgoing generators from S₀ up to s₁(ω), as in (I). Then no point of Ω₀ is in the past of a regular segment of null infinity. So O is hidden.*

*Proof.*
1. 𝒟″ = −½|χ̂|²𝒟 in vacuum. So 𝒟′(s₁) = 𝒟′(0)−∫½|χ̂|²𝒟 < 0. S₀ is compact and the condition is open, so s₁ can be chosen bounded with 𝒟′(s₁) ≤ −c < 0.
2. 𝒟 is concave. So each generator has a focal point at s ≤ s₁+𝒟(s₁)/c ≤ C.
3. In the proof of [Red] Proposition 3.2 the condition θ < 0 on S is used only to bound the affine length of outgoing generators in ∂J⁺(Ω) by a constant. Item 2 gives this bound. A generator that leaves ∂J⁺(Ω₀) earlier is no problem. The other steps are unchanged. ∎
- **This removes a condition of [E] Proposition 2 (ii):** no closed sphere through the points s₁(ω) is needed. Such a sphere can have self-intersections, because generators can cross before their first focal point. The proof avoids this.

**1.3 Converse [PROVED].** *Let S be an outer trapped sphere in E whose outgoing cone extends to the past without focal point to a section S₀ of N. Then (I) holds for S₀.* Proof: 𝒟′ < 0 at S, and Raychaudhuri. ∎ So (I) has the same content as "hidden" for such vertices, and is not an easier statement.

## 2. Control (C1): two Killing fields [NUMERICAL, `c1.py`]

**2.1 Method.** For generators with p_φ = 0 the null flow reduces to ρ̈, z, η with potential V = η⁶+ε²ρ⁶ (g_ε), and similarly for g₂. N is traced from O. S₀ = N∩{η = 1}. The scale of 𝒟 on each generator is arbitrary; only the sign and the ratio have a meaning. χ̂ is computed from the section metric, separately from 𝒟′. The Raychaudhuri identity then holds to a relative error of 1.2·10⁻⁷ or better.

**2.2 Smallest value of (LHS−RHS)/(LHS+|RHS|) over 10 generators from near the pole to near the equator** (stop at η or at the focal point; positive = (I) holds):

| solution | η = 0.6 | 0.36 | 0.2 | 0.1 | 0.05 |
|---|---|---|---|---|---|
| Kasner (−1,2,2)/3 | 0.359 | 0.909 | 0.994 | 0.9998 | 1.000 |
| g_ε, ε = 0.3 | −0.238 | −0.071 | 0.171 | 0.365 | 0.503 |
| g_ε, ε = 1 | −0.372 | −0.130 | 0.031 | 0.160 | 0.268 |
| g_ε, ε = 2 | −0.317 | −0.108 | 0.022 | 0.131 | 0.225 |
| g₂ | −0.244 | −0.150 | −0.064 | 0.011 | 0.074 |

- So (I) holds on the sampled generators of each solution, on one section. Near the poles RHS < 0; near the equator RHS > 0 and the shear closes it. Example, Kasner: generator ρ = 0.973, RHS = 0.053, LHS = 535.7 at η = 0.1.
- The margin of g₂ is small but grows as η decreases. 10 generators are not a proof. *Hidden* is proved for these solutions by [H] Theorem 2 with other spheres.
- F(ε,c), 0 ≤ c < c\*: hidden, with trapped spheres ([FS], computer-assisted). By 1.3, (I) holds there if the cones extend back to N (not checked).

## 3. Control (C2): Rodnianski–Shlapentokh-Rothman (text of both papers read at the source)

| item | statement in the source |
|---|---|
| twist | \|∇̸⊗̂b\| ~ ε, \|div b\| ~ ε²; Hawking mass ratio on N between ε²/C and Cε² (RSR, main theorem and remark) |
| shear on N | "‖χ̂‖_{L²} ~ ε^{-1}. In particular, we are in a 'large data regime.'" (RSR, remark) |
| shear outside | "\|χ̂\| ~ ε\|u\|^{-1} once v/(−u) ≳ e^{-(Cε)^{-1}}" (RSR, Section on the proof) |
| regularity | "χ̂ is only Hölder continuous as v̂ → 0", ‖α‖_{L²} ~ v̂^{-1+cε²} (RSR, same remark); γ(0) ≤ 2κ/(1−2κ) |
| reason | "this loss of regularity appears to be a genuine feature associated to the construction of κ-self-similar solutions which become small away from the cone {v̂ = 0}" (RSR, footnote) |
| interior | metric C^{1,s} in v̂, C^N in the other directions, some s > 0 (SR, Theorem 1). The first normal derivative "may be size ε^{-1} near the past light cone" (SR) |

**3.1 The two sides [OUTLINE].** The layer has width e^{-1/(Cε)}. With their pointwise bound \|χ̂\| ≲ ε^{-1}: LHS ≲ ε^{-2}e^{-1/(Cε)}+ε^{2−2δ}, at distances of order one. RHS = ½θ𝒟 = 1+O(ε^{1−δ}). **So (I) fails by a factor of order ε^{-2}, although the shear on N is of order ε^{-1}.** At larger distances (I) also fails, by 1.2, since the solution is naked.

**3.2 The separating step.** Take the model χ̂ = f₀(1−(s/ℓ)^p), where the shear is f₀ at N and small at distance ℓ, p = transversal Hölder exponent. Then
 (3.1) ∫₀^ℓ½|χ̂|² ds = ½|f₀|²ℓ·2p²/((1+p)(1+2p)).
With f₀ ~ 1/ε, p ~ ε² this is O(ε²) (their operator also rotates and mixes, which gives the faster decay above). For p ≥ 1, that is metric C^{1,1}, the factor is at least 1/3.
- **So the step "large shear on N gives a large integral" needs α bounded across N: metric C² (or C^{1,1}).** Nothing here uses more derivatives.
- *Two different properties are called "smooth N" in earlier files.* (M) the metric is smooth across N. (S) N is a smooth hypersurface. RSR fail (M). The Kasner triples other than (−1,2,2)/3, and F(ε,c) with c ≠ 0, satisfy (M), even analytically, and fail (S); they are all hidden. So in D = 4 the property that separates RSR from the known exact vertices is (M), not (S). Ledger 3.9 uses the word for both.

## 4. What smoothness imposes: no quantization

**4.1 The transversal operator [PROVED].** On N a function f of weight 0 satisfies L_L̲f = L_Yf+a∂_sf, a = (2+κ̲)s+O(s²). So a term s^p c of the outgoing shear, p > 0 not forced by lower terms, satisfies
 (4.1) ∇_Yc+(curl Y)Jc+[1+½δ+κ̲+p(2+κ̲)]c = 0.
Let ρ_N := −1−κ̲ (blueshift rate relative to the scale; 0 in flat space). Contract with c and integrate:
 (4.2) **∮(ρ_N−p(1−ρ_N))|c|² = 0**, so p/(1+p) is the mean of ρ_N with weight |c|².
- *Check of the operator* (`shear_drift.py`): general axisymmetric drift and rotation, nonround section, arbitrary transversal data. The trace-free part of Ric_AB equals LHS−RHS of (1.2) in [CH]. Three ratios: 1.00000000000000.
- p = k integer requires mean ρ_N = k/(k+1): ½, ⅔, …. If ρ_N < ½ everywhere, no free smooth term exists at order k ≥ 1. If ρ_N ≥ 0 and ρ_N > 0 almost everywhere, χ̂ is unique at order 0.
- (4.2) agrees with [Vac] 2.3: exponent 2κ/(1−2κ).

**4.2 The correct dichotomy.** *Smooth across N ⇔ for each solution c of (4.1) either p is an integer (and the logarithmic terms vanish), or the coefficient of c is zero.* The second alternative puts no condition on p. For given (γ,Y) it is a condition on the inner solution (two functions on S²).

**4.3 Counterexample to "the rate is quantized" [PROVED, from [Fam]].** F(ε,c), 0 ≤ c < c\*, ε > ½, has a regular center and a metric analytic across N. The mean of ½|σ_P|² = n−n² on the attracting circle is (5+4k)/(6+4k)², so n = 1/(6+4k), and the rate relative to the area is
 (4.3) n/(1−n) = **1/(5+4k)**, with (1−k²)(k²+4ε²) = 4c²(1+ε²).
At the pole σ = −r²/2: (1−k)/(1+k). Both vary continuously with c, from 1/9 and 0 at c = 0. So no discrete set of rates follows from (M).
- *Where something is quantized.* (i) Two commuting Killing fields and an axis: a² = 2−1/j ([H] (3.6)). The first integral |E_p| = |E_q| forbids a zero coefficient there. This needs the second Killing field. (ii) Property (S): at a fixed generator the first nonpolynomial term of N has exponent 4/(2−k) ∈ (2,4]. With a nonzero coefficient, (S) forces k = 1, so c = 0. This is a resonance of the flow of generators. It is not a statement on shear size, and hiding holds without it.

**4.4 Consequence.** Smooth and near flat data means ρ_N = O(|h|²)+(terms with zero mean): exponent not an integer ≥ 1, coefficient zero, and then χ̂ solves (1.2) with a small operator on the left. That is the source of the gap in Section 5. Quantization does not enter.

## 5. The spin-weighted form of the gap (line of the project owner)

**5.1 Answer.** *The old constant did not allow lower harmonics:* it used Λ = ℓ(ℓ+1) ≥ 6, which is the spin-2 value. *But one step was a vector-type estimate* (Cauchy–Schwarz with the full gradient of a tensor). The spin-weighted form improves it, by the factor 1.079, not 2.

**5.2 Theorem 1 [PROVED].** *In the setting of [CH] Theorem 2 (γ round, Y = εY₁, no conformal part, C^{1,s} at N, ε → 0): lim inf sup|χ̂| ≥ min_{t≥2} (t+1)/(½√t+½√(t−2)+√3) = **1.1846** (at t = 2.138).*

*Proof.* Put m = e₁+ie₂, Y₁ = ∇u+\*∇v, f = u+iv. Then
- y = Y(m) = −ðf has spin 1, h_mm = ½ððf has spin 2, and ĥ_mm = ½ðð(iv−u), |ĥ|² = 2|ĥ_mm|² (unit normalization of components h₁₁+ih₁₂);
- the operator of (1.2) on ĥ is −½(ȳ ðĥ+y ð̄ĥ)−i(curl Y)ĥ.
Eigenvalues on spin 2: ‖ðĥ‖² has the factor (ℓ−2)(ℓ+3) = Λ−6, and ‖ð̄ĥ‖² has (ℓ+2)(ℓ−1) = Λ−2. **For ℓ = 2 the first is 0.** With H = ‖h‖, t = D²/H² = mean of ½(Λ−2):
 ∮|∇_Yĥ| ≤ ½‖Y‖(√(2t−4)+√(2t))H ≤ ½(√(t−2)+√t)H².
The term with curl Y is at most √3H² as before. The other steps of [CH] Theorem 2 are unchanged. ∎
- If only ℓ = 2 occurs, the bound is 3/(1/√2+√3) = 1.230.

**5.3 How much is possible.** For each Y₁ the exact quotient (D²+H²)/∮|∇_Yĥ+(curl Y)Jĥ| is a valid lower bound. `gap.py` minimizes it over Y₁ (28×56 grid):

| degrees | ℓ = 2 | ≤ 3 | ≤ 4 | ≤ 5 |
|---|---|---|---|---|
| smallest quotient found (12, 8, 5, 3 starts) | 1.918 | 1.849 | 1.786 | 1.780 |

- So this test tensor suggests a constant near 1.78 [NUMERICAL; local minimization, the limit ℓ → ∞ is not known]. That would be a factor 1.62.
- **Upper bound for every method on N alone: 3/√2 = 2.121.** In the class Y₁ = w(θ)∂_φ, (1.2) is, at first order, a Sturm–Liouville problem for m = sin θ w′ with weight p = χ̂_θθ. With constant p the lowest eigenvalue is p = 3/2, with eigenfunction w = cos θ (no sign change of m). So sup|χ̂| ≥ 3/√2 in this class [PROVED], and profiles p = λ sin²θ/(sin²θ+d) come close: 2.441, 2.379, 2.310, 2.221, 2.165, 2.136 for d = ∞, 3, 1, 0.3, 0.1, 0.03 (`prof.py`, `prof2.py`). By Section 6 each belongs to a formal exterior.
- **So the remark can give at most the factor 1.93 on the gap, and the result still stays below 2.441, where an untrapped admissible exterior exists.** A factor of two on N is not enough, whatever its origin.

**5.4 Spinor identity.** A Witten-type identity on a ball gives ∮(H₀−|H|) ≥ 0 (Liu–Yau) on sections of N. Its boundary term contains θθ̲, and for the general spinor form also ζ. It does not contain χ̂. [STRAIN_TRAP] 5.4 found that it holds automatically for the twist data. On an outgoing cone |χ̂|² enters such identities with the sign of a positive source: this gives growth of mass, not a lower bound for χ̂. **The spinor identity gives nothing for (I).** The regular center is also not a boundary condition of spin type on N: it is a nonlocal condition (Section 7).

## 6. (I) is false without the center

**6.1 Proposition 2 [FORMAL: series in ε and in the transversal variable].** *Let γ be round, χ̂₀ with θθ component p₀ = λ sin²θ·P(cos θ), P > 0 smooth and even, λ the lowest eigenvalue of the problem in 5.3. Then there are formal vacuum exteriors, smooth at N, with Y = εw∂_φ+ε²g∂_θ+…, w not constant, whose limit at ε = 0 is the drift-free exterior with shear χ̂₀.*

*Proof.*
1. *Order ε.* The θφ equation is the eigenvalue problem. The lowest eigenfunction m₁ = sin²θ·M₁ has M₁ without zeros.
2. *Order ε².* κ̲, ζ, θ follow algebraically, since θ̲ = −2 and κ̲ = −1 at order 0. The θθ equation is m₁q₁ = R[g], with q₁ = the θφ shear and g free. For smooth q₁ one needs R = O(θ⁴) at the poles. `branch2.py` [SYMBOLIC]: R has no terms of order 0, 1, 3, and the θ² coefficient is M₀²+a/10−4aλ−12d, g = aθ+bθ³+dθ⁵+…. Choose d. Then q₁ = R/m₁ is smooth. This is the "correction with drift" that [CH] 3.2 left open.
3. *Higher orders.* At even order the θθ equation gives q in the same way, with a new free g. At odd order the θφ equation is the operator of item 1 with a source. Its one solvability condition ∮m₁·(source) = 0 is satisfied by the choice of the next even coefficient of p, which enters as ∮p_{2k}m₁² ≠ 0.
4. *Transversal orders k ≥ 1.* At ε = 0 the operator in (4.1) is multiplication by k ≠ 0. So each coefficient exists as a series in ε. ∎
- Not shown: existence of an actual smooth exterior with this expansion. The local theory for small twist is CITED only for small χ̂₀ ([Vac] 2.4).

**6.2 The limits [NUMERICAL].**

| d | λ | sup\|χ̂\| | result |
|---|---|---|---|
| ∞ | 1.72608 | 2.441 | round cones: θ(1+r/2) ≥ 0.79 up to r = 10³ (n = 32; [CH]: up to 10⁶). **Untrapped** by [CH] Proposition 1 |
| 1 | 3.26622 | 2.310 | round cones: θ < 0 at the equator from r = 28.8 (n = 32, 40, 48), so they do not decide. Cones from the section f = −0.2481y²+0.0657y⁴, y = cos θ: θ(1+r/2) ≥ 1.40 up to r = 10⁴, n = 32 and 44 (n = 24 fails at late r). **Untrapped** in that range |
| 3 | 6.72946 | 2.379 | round cones: θ < 0 at the equator from r ≈ 95–105. Not decided. A trapped sphere found at n = 16 is false (n = 24, 32, 40) |
| 0.3 | 2.04139 | 2.221 | θ < 0 at the equator from r ≈ 16.5. Not decided: neither a trapped sphere nor an untrapped foliation found |

- So sup|χ̂| is not the deciding number. The profile matters, and the choice of the section matters.
- **Consequence.** On the outer side (M), nonzero drift, and the resulting shear do not imply (I) (at the formal level of 6.1, for small ε on compact sets of r). A proof of (I) that never uses the interior is excluded at this level.

## 7. What the center adds

**7.1 First order about flat space [PROVED for each ℓ, uses MODULI 1.2].** At Y = 0 the operator in (1.2) vanishes, so with the transversal term
 (7.1) s∂_sχ̂₁ = 𝒮₁ = ½ℓ(ℓ+1)(h_u−h_v).
So χ̂₁ = 𝒮₁ log s+smooth. The coefficient ½ℓ(ℓ+1) is the coefficient of the logarithm in the solution that is regular at the center (computed there in another way). **So the first-order solution with regular center always has the logarithm, with coefficient fixed by h, and smoothness gives h = 0.** At this order center and N together leave nothing. Second order then starts from zero data and also gives nothing new ([BC] 2.3). So the center acts only at finite distance from flat space, and *no expansion about flat space can produce (I)*.

**7.2 Combination with Section 6 [CONDITIONAL on uniform C² bounds up to N, and on a slice slightly larger than P].** In 6.1, let ε → 0. If the inner side had a regular center with uniform bounds, the limit would be a drift-free vertex, so flat ([VV] Corollary 2), and χ̂₀ = 0. But sup|χ̂₀| ≥ 2.12. **So the exteriors of 6.1 with small ε are not exteriors of uniformly regular vertices.** The center excludes them, by compactness and without a constant.

**7.3 Integral identities.** Three known identities contain the center.
- [ST] (4.3) (outgoing expansion of ∂Ω against ∫n|k|²): contains θ and ζ, not χ̂.
- [C] Theorem 2 (gain = 1+loss): the loss contains α̲, not α or χ̂.
- [BC] Theorem 2 on P: ∫_P(|E|²−|B|²)dm and ∫_PE·B dm equal integrals over a section of N. By the Gauss and Codazzi equations these contain χ̂·h. This is the only one of the three that links center and χ̂, and only the product with h. The left side has no sign.
None gives a lower bound of |χ̂|. I found no other.

## 8. Conclusion

**8.1 Status of (I).**
- *Proved:* for vertices with an axis and a second Killing field, "hidden" is proved ([H]), and (I) from a section of N is verified numerically here. For F(ε,c): "hidden" ([FS]). In a C^M neighborhood of these: [E] Theorem 6 (outline).
- *Vacuous:* near flat data ([BC] Theorem 1).
- *Refuted at the formal level:* (I) for exteriors with smooth N and drift but no center.
- *No candidate counterexample to (I) itself.* It would need an interior with regular center that induces data at finite distance from flat space in the untrapped range. Confirmation: a solution of the boundary value problem with converging residual, |χ̂| on N from (1.2), and an untrapped foliation up to the future cone. The three searches of the ledger found none with an axis.

**8.2 First failing line.**
> *Let g be a nonflat smooth homothetic vertex with regular center. Then (γ,Y) is not in the set of data on N whose smooth exterior is untrapped.*

No known identity connects the center with χ̂ except through χ̂·h, and that identity has no sign. The set is not empty and has members with drift (Section 6).

**8.3 Best partial statements.** Proposition 1 (hiding without a closed sphere); Theorem 1 (gap 1.1846); (4.2) with the counterexample (4.3).

**8.4 Next steps.** (a) Prove 6.1 as an existence statement, to turn 0.10 into a theorem. (b) Do not work further on the gap constant: its limit 2.121 is below an untrapped case. (c) A useful identity must contain χ̂ quadratically and hold on P with a sign.

**One line: (I) is open (equivalent content proved in the class with an axis and a second Killing field); does not close; removes no assumed lemma and does not weaken M4.** Proposition 1 weakens only what must be shown at the end of route (T) of M4: a finite focal length on every generator, and not a closed trapped sphere.

## 9. Three places where an error is most likely

| place | check | result |
|---|---|---|
| (1.2) with drift, factor of curl Y, and (4.1) | off-shell Ricci tensor with drift, rotation, nonround section (`shear_drift.py`) | ratio 1 to 15 digits in all three components |
| Theorem 1: normalization of spin-2 components, and which of ð, ð̄ vanishes at ℓ = 2 | the quotient for w = cos θ must be 3/√2, since there p = 3/2 exactly; D²/H² must be 2 | 2.12132034, 2.00000000 |
| 6.1 item 2 and the untrapped limits | symbolic pole expansion; two resolutions; unused trace equation (≤ 2·10⁻⁵) | hold. Items 3 and 4 of 6.1 are by hand. The untrapped results use one code |

## 10. Prior work
31 December 2026: two web searches (smooth past cones and trapped surfaces in self-similar vacuum; regularity and quantized exponents at self-similar horizons), two GitHub repository searches, Zenodo skipped (three of four queries returned code 429; one returned code 200, but its body was not kept), so Zenodo was not searched. Source text of 1912.08478 and 2204.09891 searched. Nothing found on (I), on a shear gap, or on hiding in this class.
- GitHub: only the two repositories already listed in [CH] Section 8. Not opened again.
- 2412.09540 (abstract and search extract): exteriors for a scalar field, smooth on the past cone, discretely self-similar; the regular interior is open there. This is the matter analog of Section 6.
- 2605.16235, 2507.07636: search extracts only.
**No claim of novelty.**

## 11. Files (`shear_inequality/`, run inside with `../.venv/bin/python`)
`c1.py` (Section 2), `shear_drift.py` (4.1), `gap.py` (Section 5), `branch2.py` (6.1), `prof.py` (eigenvalues; d ≥ 0.1 also n = 24, 32), `prof2.py` (round cones, n = 24 to 48), `trap.py` (search for trapped sections), `untrap.py` (untrapped foliation for d = 1). Logs with the same names. `trap.log`: the value "0" for d = 3 at n = 16 is a false positive.

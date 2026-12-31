# Can symmetry-free "concentration of matter" theorems replace the spherical trapping step? (2026-12-30)

One author, no second reader. Scripts, data, and logs: `concentration/`. No other file was changed.
Labels: CITED (statement read at the source given; proof not checked), SECONDARY (statement read only as quoted in another paper), PROVED (argument written here), FORMAL, NUMERICAL (double precision), NOT READ.
Model: Einstein–massless scalar field, Ric = 2 dφ dφ. μ = 2m/r is the mass ratio. In Sections 1 to 3 the energy density of the initial data is called ρ̂, and Λ is its lower bound.

## 0. Results

| no. | statement | label |
|---|---|---|
| 0.1 | **Schoen–Yau, its later versions, and the quasi-local mass criteria cannot be the trapping step.** They assert that an apparent horizon already exists in the *same* data set. In spherical symmetry a spherical slice without a spherical trapped or marginal sphere contains no horizon of any shape. So these criteria can never hold before the spherical trapped surface. | PROVED (2.1), given the cited theorems |
| 0.2 | For a scalar field the Schoen–Yau density is ρ̂ − \|J\| = (\|φ_n\| − \|Dφ\|)² ≤ \|g(∇φ,∇φ)\|, with no symmetry assumed. It is zero for a purely ingoing wave, for a purely outgoing wave, and in vacuum. Exterior noise in ∂_vφ or in the shear does not help this criterion. | PROVED (2.2) |
| 0.3 | In 24 runs and 14 perturbed runs, the best value over all spherical slices before trapping is at most 0.28 of the Schoen–Yau threshold for √Λ·Rad. So Λ is too small by a factor of at least 13. With the flat-ball value of Rad the factor is about 50. | NUMERICAL |
| 0.4 | The criteria that do predict a *future* trapped surface are the characteristic ones: Christodoulou 1991 (spherical), Christodoulou 2009, Klainerman–Luk–Rodnianski, An–Luk, An, and An–Wu. The last five need no symmetry of the incoming radiation. | CITED |
| 0.5 | On a singular self-similar cone, amplified exterior noise satisfies the spherical criterion **before** the trapped surface in all 27 trapped runs, by 0.35 to 5.9 units of log r (median 0.75). | NUMERICAL |
| 0.6 | **The best candidate is already in the literature: An–Wu, arXiv:2609.04723, Theorem 1.5** (and An, arXiv:2401.02003, Theorem 1.1). Amplified exterior noise near a singular cone satisfies its hypotheses for noise of exponent λ < κ/2. The spherical criterion reaches λ < κ/(1−κ). The gap is a factor 2/(1−κ) in the exponent. | exponents CITED or PROVED in WCC.md; the comparison is algebra (4.2) |
| 0.7 | The gap has two separate causes: a factor 2 from the missing logarithmic criterion, and a factor 1/(1−κ) from the smaller region of existence. | FORMAL (4.3) |
| 0.8 | For data slightly above threshold, **no** criterion on the list holds before the trapped surface, not even Christodoulou's. Its best value is 0.67 to 0.86 of the threshold. | NUMERICAL |

0.9 **Plain meaning.** There are two kinds of theorem. One kind says "a black hole is already here". The other kind says "this incoming radiation will make one". We need the second kind. Theorems of this second kind exist without symmetry, and they already work next to a singular cone. But they need rougher or stronger noise than our spherical argument.

---

## 1. The criteria

Units: ρ̂ = ½(R + (tr k)² − \|k\|²) and J = div(k − (tr k)g), so ρ̂ = 8π × energy density. θ± = H ± tr k.

| criterion | hypotheses | data on | matter density? | symmetry | conclusion | source |
|---|---|---|---|---|---|---|
| **Schoen–Yau 1983** | compact M³, untrapped boundary H > \|tr k\|; ρ̂−\|J\| ≥ Λ > 0 on Ω; Rad_SY(Ω) ≥ π√(3/(2Λ)) | spacelike slice | yes, pointwise lower bound | none | apparent horizon in M | SECONDARY: 2301.08270 (1.9)–(1.10). Original not opened |
| **Yau 2001**, Thm 5.2 | the same with Λ = (2/3)c² + ρ̂−\|J\|, c = min(H−\|tr k\|) on ∂M > 0 | spacelike | no, if c is large | none | horizon in the interior | CITED math/0109053 (1.3.1) |
| **Clarke 1988** | "a theorem of Schoen and Yau is reformulated to give a condition … in terms of the density and principal pressures" | not known | yes | not known | trapped surface | abstract only; paper NOT READ |
| **Hirsch–Kazaras–Khuri–Zhang 2023**, Thm 1.5, Cor. 1.6 | ρ̂−\|J\| ≥ Λ on Ω; torical or cubical radius ≥ π√(2n/((n+1)Λ)), 3 ≤ n ≤ 7. Cube form: ρ̂−\|J\| ≥ (2nπ²/(n+1))Σℓ_i^{−2} | spacelike | yes | none | smooth horizon | CITED 2301.08270 |
| **Bizoń–Malec–Ó Murchadha 1988** | M − P ≥ (7/6)ℓ, maximal slice, weak energy condition (ℓ = proper radius, P = outward radial momentum) | spacelike, maximal | yes, integrated | spherical | trapped sphere | SECONDARY: gr-qc/9709066 (11) |
| **Guven–Ó Murchadha 1997** | M − P ≥ ℓ, dominant energy condition, slices K_L + αK_R = 0 with 1 ≤ α ≤ 2 (α = 2 is maximal; that case is due to Malec–Ó Murchadha) | spacelike | yes, integrated | spherical | horizon | CITED gr-qc/9709066 (10) |
| **Khuri 2009**, Thm 1 | min(ρ−J) + (3/32π)θ₊θ₋ > (3/2)Rad/Vol (here ρ = ρ̂/8π) | any spacelike | yes | spherical; general case conditional on a modified Jang equation | trapped sphere | CITED 0912.3533 |
| **Khuri 2015**, Thm 4.1 | \|J(Ω)\| > C·R²(Ω), J = angular momentum | spacelike | rotation | axial | horizon | CITED, JHEP06(2015)188 |
| **Shi–Tam 2005** | R ≥ 0, k = 0; m(Ω) > Brown–York mass, or m(Ω) ≥ 2 diam ∂Ω | time-symmetric slice | no | none | horizon | CITED math/0511398 (introduction) |
| **Alaee–Lesourd–Yau 2019**, Thm 1.4 | untrapped ∂Ω of positive Gauss curvature, ρ̂ ≥ \|J\|; m_*(Ω;Ω̄) > Liu–Yau mass, or m_* ≥ ¼diam ∂Ω. m_* uses Hawking masses in the Jang graph | spacelike | no | none | marginal and outer trapped surfaces | CITED 1912.01581 |
| **Mondal–Yau 2025**; **Dey–Mondal–Yau 2026** | special vacuum data for which Rad·min(H−\|tr k\|) grows through 3π/2 | spacelike, evolving | no (vacuum) | none | marginal surface forms | CITED 2511.09508 Thm 1.1; abstract of 2609.02311 |
| **Christodoulou 1991** | two spheres on one cone, δ = r₂/r₁−1 ≤ c₀: η = 2(m₂−m₁)/r₂ > c₁δ·log(1/δ) | null cone | mass flux ∫θ² | spherical | ray of S₂ **will** meet a horizon | CITED from Christodoulou 1999, pp. 192–193 |
| **An–Tan 2024**, Thm A.1 | the same with η > 2δ/(1+δ) + (δ/(1+δ))·log(1/δ), δ in (0,1) | null cone | same | spherical | same | CITED 2402.16250 (A.8) |
| **Christodoulou 2009** | short pulse of width δ with bound B; inf over angles of ∫\|χ̂\|²dv ≥ M_* > 2(1−u_*); δ small, depending on B, u_*, M_*; Minkowski past cone | null cones | none (shear) | none | trapped later | SECONDARY: 1409.6270 Thm 1.2 |
| **Klainerman–Luk–Rodnianski 2012**, Thms 3, 4 | the same bound B, but the lower bound M_* only on a ball of radius ε; trapped at r_* = c₀M_*ε⁵ | null cones | none | none, anisotropic | trapped later | CITED 1302.5951 |
| **An–Luk 2014**, Thm 1.3 | \|χ̂\| ≤ a^{1/2} with 7 angular derivatives; inf ∫₀^δ\|χ̂\|² ≥ 4bδa^{1/2}; b₀ ≤ b ≤ a, δa^{1/2}b < 1; Minkowski past cone | null cones | none | none | trapped later. **Scale-critical** | CITED 1409.6270 |
| **Zhao–Hilditch–Valiente Kroon 2023** | An-type bound; ∫ u_∞²(\|σ\|² + 3φ₀²)dv ≥ a at every angle; Minkowski past cone | null cones | shear and scalar flux together | none | trapped later | CITED 2304.01695 Thm 2 |
| **An 2024**, Thms 1.1, 13.1 | past cone = Christodoulou's naked singularity; ∫₀^v(\|χ̂\|² + (Δ∂_vφ)²)dv′ = f·v with 0 ≤ f ≤ 1 and f ≥ m > 0 on **one ball**; f may decay like (log log 1/v)^{−1/2} | null cones, singular past cone | shear and scalar flux | none in the exterior; interior spherical | horizon hides the singularity | CITED 2401.02003 |
| **An–Wu 2026**, Thms 1.4, 1.5 | nearly round self-similar cone with Ω² ≲ \|u\|^κ; excess of \|χ̂\|²+\|∂_vφ\|² ≥ v^{2λ}/C on one ball, differences ≤ Cv^λ; 0 < λ < κ(2N−3)/(2(2N+3κ)) → κ/2 | null cones, singular past cone | shear and scalar flux | none, also in the interior | trapped surface on every ray v < ε₁ | CITED 2609.04723 |

- 1.1 *Rad_SY* (from 2301.08270): the supremum over closed curves Γ that bound a disc in Ω of the largest r such that the r-neighborhood of Γ does not meet ∂Ω and Γ does not bound a disc in it. For a flat ball of radius ℓ it is ℓ/2 (Khuri 2015).
- 1.2 *Known restriction, CITED.* No maximal slice satisfies Schoen–Yau or its torical version (2301.08270, after Thm 1.5). Khuri notes that it needs a large density on a **large** region.
- 1.3 *Search.* arXiv listings, papers since 2020 that cite Schoen–Yau (OpenAlex), and web searches. I found no version of Schoen–Yau on a null cone. This is not a complete search.
 - 1.3.1 The extracted text of math/0109053 is unclear on the coefficient of c² in Theorem 5.2. I use 2/3. The closing remark of that paper has 2c²/3, and the threshold Rad·c = 3π/2 of Mondal–Yau agrees only with 2/3.

## 2. What the slice criteria mean for a scalar field

2.1 **Proposition 1 [PROVED].** Let a spherical spacelike slice Σ from a regular center have θ₊ > 0 and θ₋ > 0 on every sphere of symmetry. Then Σ contains no closed surface with θ₊ = 0 or θ₋ = 0, of any shape.
- *Proof.* Let S be such a surface, and let p be a point of S where r is largest. S touches the sphere S_r at p from inside. So H_S(p) ≥ H_{S_r}, the tangent planes agree, and tr_S k = tr_{S_r}k at p. So θ±(S) ≥ θ±(S_r) > 0 at p. ∎
- So every slice criterion of Section 1 is a **detector**. In our model it holds only after a spherical marginal sphere exists on that slice. The detector is redundant there.
- The boundary quantities that are allowed to be large (Yau 2001) do not change this.

2.2 **Proposition 2 [PROVED, no symmetry].** For Ric = 2dφdφ: ρ̂ = φ_n² + \|Dφ\|², \|J\| = 2\|φ_n\|\|Dφ\|. So
 (2.1) ρ̂ − \|J\| = (\|φ_n\| − \|Dφ\|)² ≤ \|φ_n² − \|Dφ\|²\| = \|g(∇φ,∇φ)\|.
- *Proof.* The first two are the constraint equations G_nn and G_ni for G = 2dφdφ − g\|∇φ\|². The inequality is (a−b)² ≤ \|a²−b²\| for a, b ≥ 0. ∎
- So the role of "density" is played by the invariant \|g(∇φ,∇φ)\|. It equals 4\|φ_uφ_v\|/Ω² in spherical symmetry: both an ingoing and an outgoing wave are necessary at every point of Ω.
- Λ > 0 on Ω excludes every point where ∇φ is null or zero. An oscillating φ_v (noise) has such points at every scale.
- In vacuum ρ̂ − \|J\| = 0. So the criterion says nothing for shear noise.

2.3 **Along any spherical slice [PROVED].** ρ̂ − \|J\| = 4·min(\|φ_v\|dv/ds, \|φ_u\|\|du\|/ds)². So
 (2.2) √Λ·length ≤ 2∫min(\|φ_v\|dv, \|φ_u\|\|du\|). Schoen–Yau needs √Λ·Rad ≥ 3.85.
- In a thin collar of width σ (in log r) around a singular cone, the right side is about 2∫\|θ\|dσ ≤ 2(σ∫θ²dσ)^{1/2}. This step uses values on one cone. FORMAL.
- With the largest ∫θ² that the spherical criterion permits without trapping, ∫θ² ≈ σ(2+log 1/σ):

| σ | η needed by the spherical criterion | η ≈ 1 (short-pulse criteria): factor | 2∫\|θ\|dσ at the spherical threshold | needed by Schoen–Yau: factor |
|---|---|---|---|---|
| 0.1 | 0.39 | 3 | 0.41 | 9 |
| 0.03 | 0.16 | 6 | 0.14 | 27 |
| 0.01 | 0.065 | 15 | 0.051 | 75 |
| 0.001 | 0.0089 | 112 | 0.0060 | 645 |

 The last factor applies to √Λ·Rad with Rad ≤ length. For a shell Rad ≤ width/2, so the factor doubles.

## 3. Numerical test

3.1 **Method.** A frozen copy of refcode/ref.py (`ref_copy.py`, two more fields stored). Families: one pulse v·e^{−((v−1.2)/.35)²}; a pulse pair e^{−((v−1)/.3)²} − .55e^{−((v−2.2)/.5)²}; a wave packet sin(6v)e^{−((v−1.5)/.6)²}. s = s*(1+ε), ε = 0.1, 10⁻², 10⁻⁴, 10⁻⁶, −10⁻², −10⁻⁴, −10⁻⁶, −10⁻⁹. Grids clustered at the first singular ray. "Before" = all cones earlier than the first cone with a sphere r_v ≤ 0.
- *Schoen–Yau and Yau.* I search **all** spherical slices by dynamic programming and maximize over Λ. I use Rad ≤ proper radius, which favors the criterion.
- *M − P ≥ ℓ, Khuri.* Slices K_L + αK_R = 0 with α = 1, 2 from the center, integrated through the numerical spacetime.
- *Alaee–Lesourd–Yau.* I take m_* ≤ Misner–Sharp mass m(∂Ω). Then the first form needs m/(r(1−√(1−μ))) > 1. FORMAL.

3.2 **Results.** Entry = largest value before the trapped surface, divided by the value that the hypothesis needs. 1 = the hypothesis holds.

| criterion | above threshold | below or at threshold | flat ball | factor missing before trapping |
|---|---|---|---|---|
| Christodoulou / An–Tan | 0.67 to 0.86 | 0.33 to 0.41 | 0 | 1.2 to 1.5 in η |
| short pulse: η ≥ 1 for δ ≤ 0.1 | 0.15 to 0.33 | 0.07 to 0.09 | 0 | 3 to 7 |
| Schoen–Yau, √Λ·Rad with Rad ≤ ℓ | 0.16 to 0.28 | 0.22 to 0.27 | 0 | ≥ 3.6 (≥ 13 in Λ) |
| the same, half-width of shells | 0.09 to 0.14 | 0.11 to 0.13 | 0 | ≥ 7 (≥ 50 in Λ) |
| Yau 2001 with boundary term | 0.45 to 0.49 | 0.46 to 0.54 | **0.42** | ≥ 2; almost no gain over flat space |
| M − P ≥ ℓ, slices without a marginal sphere | 0.47 to 0.92 | 0.24 to 0.30 | 0 | ≥ 1.1 |
| M − P ≥ ℓ, slices that reach a marginal sphere | 0.75 to 0.93 | – | – | **not satisfied when the sphere forms** |
| Khuri 2009 | 0.35 to 0.47 | 0.35 | **0.33** | ≥ 2.1 |
| Alaee–Lesourd–Yau (mass form) | m/m_LY down to 0.59; never > 1 | ≥ 0.84 | → 1 | cannot hold before trapping |
| An–Luk: largest b with mean(2θ²) ≥ 4b·sup√2\|θ\| | 0.95 to 2.8 | 0.40 to 0.45 | 0 | b₀ is not given; past cone must be flat |

- 3.2.1 **No symmetry-free criterion holds before or at the formation of the trapped sphere** in any of these runs. For the slice criteria this must be so (2.1).
- 3.2.2 Inside the trapped region the Schoen–Yau quantity reaches 0.7 to 1.45 with Rad ≤ ℓ. So with the true Rad it is not shown to hold there either.
- 3.2.3 Christodoulou's criterion is sufficient, not necessary. Weakly supercritical data form trapped surfaces without it.
- 3.2.4 *Values do not depend on the distance to the threshold* from ε = 10⁻² to 10⁻⁶. This is expected: the threshold solution repeats itself at smaller scales.

3.3 **Threshold data with perturbed exterior** (`perturb.py`). s = s*(1−10⁻⁹), and A(v−c)₊^p is added outside the first singular ray c. p = 0.3, 0.5, 1; 14 runs, all trapped.
- Christodoulou's criterion before trapping: 0.56 to 0.88 in ten runs. It holds before the trapped sphere in four runs with large A (A = 10 on the first cone already; pair, A = 3: two or three stored cones earlier).
- Schoen–Yau ≤ 0.27 and Yau ≤ 0.48 in all 14 runs. The perturbation does not raise them. This agrees with 2.2.
- Here the cone is singular only down to a finite scale, so the amplification is limited. The next test removes this limit.

3.4 **Exterior noise on a self-similar singular cone** (`collar.py`; a = 0.65, critical exponent e = a/(1−a) = 1.857; collar σ ≤ 0.05; power A·v^p or noise of regularity p; code of wcc/noise_cone.py).

| p | trapped | time of trapping (log r) | spherical criterion holds earlier by (min, median, max) | largest Schoen–Yau bound in the collar |
|---|---|---|---|---|
| 0.2 | 7 of 7 | 2.2 to 5.7 | 0.35, 0.85, 1.5 | 0.16 |
| 0.5 | 7 of 7 | 3.6 to 8.9 | 0.55, 0.65, 0.85 | 0.14 |
| 1.0 | 7 of 7 | 5.3 to 17.4 | 0.40, 0.85, 1.15 | 0.14 |
| 1.5 | 6 of 7 (time limit 30) | 13.9 to 24.1 | 0.55, 1.15, 5.9 | 0.08 |

- Without a perturbation the spherical value is 0.14, constant in time.
- So near a singular cone the logarithmic criterion is the correct one. It is necessary to have it, or a substitute, without symmetry.
- The Schoen–Yau bound stays a factor 6 or more below its threshold up to the moment of trapping.

3.5 **Accuracy.** 801 and 1601 rays give the same "before" entries to 0.1 %, except the An–Luk number in one run (37 %, a very narrow interval). Both evaluations use about 400 cones and rays, so this tests the evolution and not the search. For one run, halving the search grid changes the Schoen–Yau value by less than 1 %, and a larger set of slopes raises it by 4 %.
- The coarse integration of slices gave (M−P)/ℓ above 1 without a marginal sphere in three runs. That would contradict the cited theorem. With a finer step and grid (`slicecheck2.py`) all three fall to 0.61 to 0.75, and the slices with a marginal sphere give 0.89 to 0.97. So the three values were discarded.
- The runs of 3.3 use 801 rays only.

## 4. Which criterion can be the trapping step?

4.1 **Only the characteristic, scale-critical ones.** In the variables of WCC.md: Ω² on the cone behaves like e^{−γ}, so κ = ⟨a⟩ for a self-similar cone, and noise v^λ in ∂_vφ or in the shear becomes θ = v^λe^{γ}.

4.2 **Comparison of exponents.** Noise v^λ is destroyed-by-trapping up to:

| argument | condition | solution 1 (a = 0.386) | solution 2 (a = 0.661) | solution 3 (a = 0.767) |
|---|---|---|---|---|
| An 2024 (Christodoulou's naked solutions) | λ = 0, up to iterated logarithms | 0 | 0 | 0 |
| **An–Wu 2026** | λ < κ/2 | 0.193 | 0.331 | 0.384 |
| logarithmic criterion in the same region v ≤ \|u\| | λ < κ | 0.386 | 0.661 | 0.767 |
| spherical, WCC.md Theorem 1 | λ < κ/(1−κ) | 0.63 | 1.95 | 3.29 |

 The three columns only insert numbers into the formulas. An–Wu assume a nearly round cone with data small compared with κ. Solutions 1 to 3 are not shown to satisfy this, and they are echoing, not self-similar.

4.3 **Origin of the gap [FORMAL].**
- An–Wu trap where the focusing term v^{1+2λ}/\|u\|^{1+κ} exceeds a constant. This is η ≥ const. They use it on v ≈ \|u\|, the edge of their region of existence. So \|u\|^{2λ−κ} ≥ const, which is λ < κ/2.
- At v ≈ \|u\| the local width is δ ≈ v·e^{−γ}/\|u\| = \|u\|^κ. The logarithmic criterion needs only η ≥ Cδ·log(1/δ), that is θ² = \|u\|^{2λ−2κ} ≥ C·log(1/\|u\|). This is λ < κ. **So η ≥ const asks for more concentration than necessary, by a factor 1/(δ·log(1/δ)).** For δ = 0.01 this is about 15.
- In spherical symmetry the solution exists up to fixed local width, v ≈ \|u\|^{1−κ}. This gives λ(1−κ) < κ.

4.4 **Two missing estimates.**
- *(E1)* Replace Minkowski space by a singular self-similar cone in An–Luk. Trapping if inf over angles of ∫(\|χ̂\|² + (Δ∂_vφ)²) ≥ Cδ·log(1/δ), or ≥ 4bδa^{1/2} with a a large constant. Gain: κ/2 → κ. An–Luk prove this over a flat cone. Their large constant costs only a fixed shift in log r, because θ grows like a power of 1/\|u\|. It costs nothing in the exponent.
- *(E2)* Existence without symmetry up to local width δ ≈ small constant, that is v ≤ c\|u\|^{1−κ}. Gain: κ → κ/(1−κ).
- *Angular localization costs nothing in the exponent.* An–Wu already treat one ball, with losses \|u\|^{−δ₁}, δ₁ arbitrarily small.

4.5 **Use with the random-data theorem (WCC.md 3.8) [FORMAL].** An–Wu's result is close to hypothesis (I) for nearly round self-similar cones and noise exponents p < κ/2. Three points are missing.
- They assume the lower bound v^{2λ}/C for every small v. Brownian-type noise has zeros at all scales and fails this. The integral form of An 2024, required only at a sequence v_n → 0, is sufficient for the focusing step. Fresh noise satisfies that form almost surely, by its scaling.
- The scalar excess \|φ₀′+w\|² − \|φ₀′\|² contains a term linear in w, with either sign. Shear noise on a shear-free cone does not have this problem.
- Their cones are exactly self-similar at leading order, not general.
 If these are repaired, exterior noise without symmetry traps for a class of cones, with roughness below κ/2. In smooth classes it gives nothing, as before.

## 5. Verdict

| criterion | useful as trapping step near a singular cone? |
|---|---|
| Schoen–Yau, Yau, Clarke, Hirsch et al., Alaee–Lesourd–Yau, Shi–Tam, Khuri, Bizoń–Malec–Ó Murchadha | **No.** They detect a horizon that is already in the data. The Schoen–Yau density ignores one-directional radiation |
| Mondal–Yau, Dey–Mondal–Yau | **No**, in the present form. Needs a large region with a strongly curved boundary, not a small scale near a point |
| Christodoulou 2009, Klainerman–Luk–Rodnianski | Mechanism yes, theorem no. Past cone must be flat, δ is not explicit, and η ≥ const |
| An–Luk | Correct scaling. Past cone must be flat. The extension (E1) is the natural next theorem |
| **An 2024, An–Wu 2026** | **Yes, for rough noise.** λ < κ/2, against κ/(1−κ) in spherical symmetry |

5.1 **Recommendation.** Stop the slice criteria. Work on (E1): it is a well-defined estimate, it doubles the exponent, and it combines two published arguments. My probability that (E1) holds for small κ: 75 %. That it can be proved by an expert group within 2 years: 40 %. Judgments.

## 6. Not checked

- 6.1 Schoen–Yau 1983, Bizoń et al. 1988, and Christodoulou 1991 and 2009 were read only through later papers. Clarke 1988: abstract only.
- 6.2 No cited proof was checked. An–Wu, An, Mondal–Yau, and Dey–Mondal–Yau are read as preprints.
- 6.3 Non-spherical slices were not searched numerically. Proposition 1 covers spherical slices only. For a non-spherical slice in the untrapped spherical region the same maximum argument needs a comparison along null cones, and I did not write it.
- 6.4 The identification of κ with ⟨a⟩ uses \|u\| ≈ r on the cone and Ω² ≈ e^{−γ}.
- 6.5 Only one value, a = 0.65, in 3.4. "Trapped" there means a > 200.
- 6.6 The estimate of m_* in 3.1 is not derived from its definition.

## 7. Files (`concentration/`; run inside after `. ./env.sh` with `$PY`)

crit_lib.py (criteria; self-test in flat space), main.py → main.jsonl (3.2), perturb.py → perturb.jsonl (3.3), collar.py → collar.jsonl (3.4), conv.py, slicecheck.py, and slicecheck2.py (3.5), tab.py (tables), ref_copy.py and crit_copy.py (copies). main.py resumes; each run takes 7 to 60 s.

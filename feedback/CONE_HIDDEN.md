# Is every homothetic vacuum vertex with regular center and smooth past cone hidden? (2026-12-31)

One author (AI), no second reader. Scripts and logs: `cone_hidden/`.
Labels: **PROVED** (argument here, not refereed); **SYMBOLIC**; **NUMERICAL** (n = number of Gauss–Legendre points in cos θ); **CITED**; **OUTLINE**; **CONDITIONAL**; **FORMAL**; **OPEN**; **REFUTED**.
[ST] = STRAIN_TRAP, [E] = EXTERIOR, [Vac] = VACUUM, [VV] = VACUUM_VERTEX, [VS] = VERTEX_SEARCH, [BC] = BOTH_CONES, [C] = CENTER, [Red] = FULL_WCC_REDUCTION, RSR = arXiv:1912.08478, SR = arXiv:2204.09891.
O vertex, N past cone, H future cone, E = region between them, L_K g = 2g, K = aL − L̲ + Y, g(K,L) = 2, g(L,L̲) = −2. On a section S of N: metric γ, h = trace-free part of ½L_Yγ, δ = div Y, θ̲ = −2+δ, κ̲ and torsion ζ from [ST] (5.1), (5.2), outgoing expansion θ, outgoing shear χ̂.

## 0. Results

**The question does not close.** "Always hidden" is neither proved nor refuted, and there is no candidate for a naked smooth vertex. The expected criterion, one number computed from (γ,Y), is refuted for the exterior alone.

| no. | statement | level |
|---|---|---|
| 0.1 | **Hiding is not a function of (γ,Y).** The smooth exteriors with γ round, Y = 0, outgoing shear χ̂_θθ = λ sin²θ all have the same data on N: Hawking mass 0, torsion 0, shear flux 0, no trapped section of N. For λ = 4, 5, 8, −8 an outer trapped sphere encloses O. For 15 values of λ from −2 to 1.726 there is none up to r = 10⁴ to 10⁶, with θ > 0 there | smooth exteriors exist: CITED; the two outcomes: NUMERICAL; "none exists" follows from θ > 0: PROVED (2.3) |
| 0.2 | **Linear equation for χ̂ on N** in terms of (γ,Y), general drift (1.2) | PROVED; SYMBOLIC-numerical check for rotation; exact check on Kasner |
| 0.3 | **Shear gap.** Take γ round, Y = εY₁, Y₁ L²-orthogonal to the conformal fields, C² up to N. As ε → 0, lim inf sup\|χ̂\| ≥ 3/(1+√3) = 1.098. The metric does not tend to flat space in C¹ although (γ,Y) does. The center is not used | PROVED (3.1) |
| 0.4 | The gap is below the hiding threshold. In the family of 0.1 sup\|χ̂\| = √2\|λ\|, so untrapped exteriors go up to sup\|χ̂\| = 2.44 | NUMERICAL |
| 0.5 | At λ_c = 1.726079 a rotation Y = εw(θ)∂_φ, w not constant, can be added at first order with N smooth. The exterior at λ_c is untrapped out to r = 10⁶ | NUMERICAL. Second order: OPEN |
| 0.6 | So "smooth N and nonzero drift imply hidden" has no support from the exterior. The center must enter with a constant of order one | consequence of 0.1, 0.4, 0.5 |
| 0.7 | The family Y = ε cos θ ∂_φ of the task is void for every ε ≠ 0: it has no exterior that is C¹ at N. The window ε < 0.961 of [ST] is empty | PROVED in [VS] Section 6; re-derived here with (1.2) |
| 0.8 | Large outgoing shear with bounded α traps | CONDITIONAL (2.4), NUMERICAL for λ = 4, 5, 8, −8 |

**Plain meaning.** We asked if the light cone that arrives at the singular point already decides whether that point is covered. It does not. Two exteriors can agree in every quantity measured inside this cone, and one is covered and the other is not. The deciding quantity is the shear of the light that leaves the cone. Smoothness forces this shear to be at least a fixed size, but that size is smaller than the size that covers the point.

**Implication:** a proof of "always hidden" needs one more inequality, which uses the center and bounds the outgoing shear from below by a larger constant. **Verdict: bad for the proposed criterion, good for the precise form of the missing step, neutral for censorship.**

## 1. The problem, top down

1.1 **Which problem is well posed.**
- *Outward from N:* the reduced equations are singular at N, where a = 0. (γ,Y) alone is not enough. At first transversal order χ̂ solves (1.2). If the operator on the left has a kernel, χ̂ has free parts; for Y = 0 the whole of χ̂ is free. With C^{1,s} regularity there is an additional free term of order v^{1+s} ([E] 1.2, [Vac] 2). RSR use this term.
- *Inward from N:* toward the center the reduced system is of mixed type, because K is spacelike near N if Y ≠ 0 ([HIDDEN] 2.2). It is a boundary value problem and not an evolution. "Regular center" is one condition per free function (index 0, [C] 2.4). No closed form of this condition on (γ,Y) is known.
- *So smoothness at N already restricts (γ,Y).* The statement "(γ,Y) is free" in [ST] 0.8 is correct for the constraint equations on N, and not for smooth metrics near N. Example: 0.7.

1.2 **The equation for χ̂ [PROVED].** The equation of the outgoing shear is ∇̂_L̲χ̂+½θ̲χ̂+κ̲χ̂ = ∇⊗̂ζ+ζ⊗̂ζ−½θh. By homothety χ has weight 0, so L_L̲χ = L_Yχ on N. This uses that the transversal term v∂_vχ̂ tends to 0 at N, which holds in C^{1,s}. Hence
 (1.2) **∇_Yχ̂ + (curl Y)Jχ̂ + (1+½δ+κ̲)χ̂ = ∇⊗̂ζ + ζ⊗̂ζ − ½θh =: 𝒮,** J = rotation of trace-free tensors by one right angle.
- Multiply by χ̂ and integrate: **∮(1+κ̲)|χ̂|² = ∮χ̂·𝒮.** The divergence term cancels exactly.
- *Check, rotation* (`shear_symbolic.py`): Y = w(θ)∂_φ, γ round, m = sin θ w′, x = m²/4, p = χ̂_θθ, q = χ̂_θφ. Then mq−xp = 𝒮_p and −mp−xq = 𝒮_q. With θ, ζ of [ST] all Ricci components tangent to the sections vanish (< 10⁻¹³⁰ at one point, for ε = 0.3 and 1.7).
- *Check, drift:* Kasner (−1,2,2)/3, section t = 1, equator: χ̂ = ±3/2, h = ∓½, δ = −1, κ̲ = −5/3, θ = 7/3. Left side −7/4; right side −7/3+7/12 = −7/4.

1.3 **Complete proof with assumed lemmas.**
> (A1) [assumed] *Outward control:* the smooth exterior is determined by the values on N, and on the cones used |α| is bounded in terms of them.
> (A2) [assumed, **missing inequality**] *For a nonflat smooth homothetic vertex with regular center there is a section of N such that on every outgoing generator, before a conjugate point,* ∫₀ˢ½|χ̂|²𝒟 ds > 𝒟′(0), *with 𝒟² the area density, and these points are joined by one sphere.*

*Theorem [PROVED, given (A2)].* Then 𝒟′ < 0 at these points, since 𝒟″ = −½|χ̂|²𝒟. The sphere is outer trapped and O is hidden ([Red] Proposition 3.2). ∎
(A1) is needed only to replace (A2) by an inequality on N. (A2) is close to a restatement of "hidden". Its content is the split: smoothness at N gives a first lower bound of χ̂ (Section 3), and the center must supply the rest.

## 2. The exterior

2.1 **A family with fixed (γ,Y).** Let Y = 0, γ round. Then κ̲ = −1, ζ = 0, θ = 2, θ̲ = −2, h = 0, and (1.2) reads 0 = 0. For each smooth trace-free χ̂ there is a smooth exterior (RSR 1705.09674, Theorem 1.3, CITED through [E]). With a regular center it is flat ([VV] Corollary 2). Every quantity on N built from γ, Y, κ̲, ζ, θ, θ̲, χ̲̂ has the flat value.

2.2 **Reduced equations** (`gen.py`, `ext.py`; axisymmetric, no twist):
 g = e^{−2T}[−2dTdr+V dT²+e^{2A}(dθ−β dT)²+sin²θ e^{2B}dφ²], K = −∂_T.
- N is r = 0. The cones T = const are outgoing and r is affine on them. H is r → ∞. Flat space is V = 2r, e^A = e^B = 1+r/2.
- Four Ricci equations are evolved in log r. The trace equation is not used and serves as the test.
- Other sections: T → T+f gives γ_f = e^{2f}(round), θ_f = 2K(γ_f), and χ̂_f = χ̂ − 2·tf(∇²f−df⊗df) as tensors with two lower indices.
- *Controls:* flat space on two deformed sections: V/2r−1 has mean below 10⁻⁶ (n = 16, 24). The trace residual decreases with n: 8.9·10⁻⁵ → 7.5·10⁻⁷ for λ = 1.5, n = 20 → 28.

2.3 **Result for χ̂_θθ = λ sin²θ [NUMERICAL].**

| λ | exterior | n |
|---|---|---|
| −2 to 1.5 (−2, −1.5, −1, −0.5, −0.3, −0.1, 0.1, 0.3, 0.5, 0.8, 1, 1.2, 1.5) | θ > 0 up to r = 10⁴, rθ/4 → 1 within 1.5 % : not hidden | 20, 28 |
| 1.6; 1.72608 | θ > 0 up to r = 10⁶; min θ(1+r/2) = 1.24; 0.78 | 44, 60 (n = 32 fails at large r) |
| 1.8; 1.9; −2.5 | the run on the round cones breaks down at r = 75; 32; 7·10⁴ to 5·10⁵ (later for larger n). Not decided | 32, 44, 60 |
| 3; −3; −5 | not decided: λ = 3 gives a trapped sphere for n = 24, 32 and not for 40, 48; −5 only for n = 32 | 24 to 48 |
| 4; 5; 8; −8 | **outer trapped sphere** on the cone of a section with f = c₁y²+c₂y⁴+c₃y⁶, y = cos θ, at r = 0.33; 0.205; 0.14; 0.67 | 24, 32, 40, 48 agree in the sign |

> **Proposition 1 [PROVED].** *If E is foliated by smooth outgoing cones T = const with θ > 0, then E contains no outer trapped sphere that encloses O.*
*Proof.* Let S be such a sphere. At one of the two extrema of T on S it touches a cone C from the future side of C, with the same outgoing normal. There θ(S) ≥ θ(C) > 0. ∎
- So for this family the answer to Task 4 is: **hidden only above a threshold,** 1.726 < λ* ≤ 4 for λ > 0 (if there is one switch). Below it the solution approaches the future cone (computed to r = 10⁴ to 10⁶).
- `scan.jsonl` contains "trapped" entries for |λ| ≤ 3 at n = 18. They are false: they do not survive n = 24, 32, and for λ = 1, 1.5 they contradict Proposition 1.

**Consequence: the proposed criterion is REFUTED (on the numerical evidence of the table).** *No scale-invariant number computed from (γ,Y), and so none of 2m/r, ∮|ζ|², or the shear flux on N, decides hiding for all smooth exteriors.* The test uses Y = 0, where χ̂ is free. For Y ≠ 0 without resonance (1.2) fixes χ̂ from (γ,Y), so a criterion exists in principle, but it cannot be continuous at flat data [FORMAL]: the rotations of 3.2 with λ = 1.726 and λ = 4.278 both have (γ,Y) → flat, and the first limit is untrapped, the second lies between the trapped values 4 and 5. STABLE_HIDDEN has such a number because there the smooth solution fixes the outgoing derivative at the cone (P₀ ∈ [1,1+α]). In vacuum the analog of P₀ is χ̂, and it is independent of the mass on N.

2.4 **Sufficient condition [CONDITIONAL].** *Let sup|χ̂| = M on N, |χ̂| ≥ cM off a neighborhood U ≠ S² of its zeros, (γ,Y) bounded, and |α| ≤ CM for s ≤ C₁/M². For M large, O is hidden.*
*Proof.* A trace-free tensor on S² has zeros, so round sections do not suffice. Choose a fixed f with θ_f < 0 on U (for γ round, Y small: 2K(γ_f) < 0, that is Δf > 1 on U; possible since only the mean of Δf must vanish). Off U, θ_f ≤ C₂. χ̂ changes by O(1/M) for s ≤ C₁/M², and θ′ ≤ −½c²M². So θ_f < 0 everywhere at s = 4C₂/(c²M²) if C₁ is larger than this constant. ∎
- The construction with f is in [Vac] 5.2 (formal, by Kazdan–Warner). New here: the hypothesis stated on α, and the test with λ = 4, 5, 8, −8. [Vac] 5.3 explains why the hypothesis can fail for small twist.
- **RSR has M ~ 1/ε on N (their remark, L² norm) and no trapped sphere.** The hypothesis on α fails there: α ~ v^{−1+cε²}. So a condition on χ̂ on N alone cannot be sufficient without C² regularity.

## 3. What smoothness and the center force

> **Theorem 2 (shear gap) [PROVED].** *Let γ be round, Y = εY₁, Y₁ ≠ 0 smooth and L²-orthogonal to the conformal fields, and let g_ε be homothetic vacuum exteriors with these data, C² up to N (C^{1,s} suffices). Then lim inf_{ε→0} sup_N|χ̂| ≥ 3/(1+√3) ≈ 1.098.*

*Proof.* Write Y = ∇u+*∇v, split h = h_u+h_v, ĥ = h_v−h_u. To first order κ̲ = −1+½δ, ζ = ½div h−½dδ, θ = 2, so on the part of degree ℓ, with Λ = ℓ(ℓ+1): 𝒮 = +½Λh_u−½Λh_v.
1. −∮ĥ·𝒮 = ½ΣΛ‖h_ℓ‖² = D²+H², H = ‖h‖₂, D = ‖div h‖₂, since D² = Σ½(Λ−2)‖h_ℓ‖².
2. By (1.2), 1+½δ+κ̲ = δ+O(ε²). Integrate by parts; the terms with δ cancel: ∮ĥ·𝒮 = −∮χ̂·(∇_Yĥ+(curl Y)Jĥ) up to higher order.
3. ‖Y‖₂ ≤ H/√2, ‖∇ĥ‖₂² = 2D²−2H², ‖curl Y‖₂ ≤ √3 H (all from Λ ≥ 6).
4. So D²+H² ≤ sup|χ̂|·(H√(D²−H²)+√3 H²)+o(ε²). With t = D²/H² ≥ 2 the quotient (t+1)/(√(t−1)+√3) is smallest at t = 2. ∎
- *Why γ round is no loss for small data:* uniformization, a diffeomorphism, and a change of section.
- *Conformal part.* A rotation or boost of order one in Y weakens the bound to order ε. The class [Vac] 5.5 is of this type. So the theorem is not a statement on all data.
- *Known before:* the source −¼Λ and the formal statement "of order one" ([Vac] 5.1, 5.4). New: the constant and the proof without inversion of the transport operator.
- *Consistent with:* RSR (1/ε); Kasner (sup|χ̂| ≥ 3/√2 = 2.12, data not small); the value √2λ_c = 2.44 in 3.2.

3.1 **The center.** Near flat data the regular solution has size ε on slices away from N, and Theorem 2 requires χ̂ of order one at N. Both together are impossible in the smooth class ([BC] Theorem 1, [Vac] Theorem 4). In quantitative form [CONDITIONAL]:
 (3.1) *if every smooth vertex with data of size η ≤ η₀ satisfies sup_N|χ̂| ≤ C_c η, then η ≥ c₀ = min(η₀, 1/C_c) up to the higher-order terms.*
C_c is not computed, so **no number c₀ for (γ,Y) is obtained.** Also there is no threshold in (γ,Y) to compare it with, by Section 2. The comparison must be made in χ̂: gap 1.098, against a hiding threshold between 2.44 and 5.7 in the test family. **The gap is too small by a factor between 2.2 and 5.2.**

3.2 **Drift near the test family** (`branch.py`). Add Y = εw(θ)∂_φ to (round, λ sin²θ). At first order (1.2) is −λ sin²θ·m = 𝒮_q[m], a singular Sturm–Liouville problem in y = cos θ for m = sin²θ·M. Smooth solutions exist for λ = 1.726079, 4.278373, 8.038961, … (n = 16, 24, 32 agree to 8 digits).
- At second order a pure rotation is excluded at the poles ([VS] Section 6). A correction with drift toward or away from the poles, of order ε², is necessary. Its existence was not checked.
- If this branch exists, it contains smooth exteriors with nonzero drift near an exterior that is untrapped at least to r = 10⁶.

3.3 **The family of the task.** For Y = ε cos θ ∂_φ, (1.2) gives p → 3/2 and |q| → |ε| at the poles. A continuous axisymmetric trace-free tensor is 0 there. So no C¹ exterior exists for ε ≠ 0. As ε → 0, p → 3/2 for all θ, and not 0. The probe was therefore made with the family of Section 2. A family with nontrivial γ and drift was not integrated: a general choice of (γ,Y) is not smooth at N, by the same mechanism at attracting orbits of Y. The known admissible families g_ε and F(ε,c) are hidden for all parameters (ledger 3.7).

## 4. The balance law

With T = ½(L+L̲) the trace-free tangential part of k at N is −½(χ̂+h). In the test family √6|k_tf| ≥ 1.73|λ| there.
- Strain 1 is reached at λ = 0.58. The exterior stays untrapped up to λ = 1.726, where this number is 2.99. **So the size of strain that the balance law requires does not force an exterior trapped sphere.** (These exteriors have no regular center, so this refutes the implication through data at N, and not the statement for vertices.)
- For small data the shear gap is stronger than the balance law: it gives √6|k_tf| ≥ 1.34 at one point of N.
- (4.1) of [ST], 8π−2∮|ζ|², is 8π for the whole test family, hidden or not. It contains no information on the exterior.

## 5. Control: Rodnianski–Shlapentokh-Rothman

Read: the source of 1912.08478 (abstract, main theorem and remarks, part of Section 3); abstract of 2204.09891.

| hypothesis here | RSR exterior and SR interior |
|---|---|
| regular center | RSR: exterior only, no center. SR: interior glued in, so yes. **The task text says "without a regular center"; this is true of 1912.08478 alone** |
| smooth past cone | **fails:** metric C^{1,cε²} across N, α ~ v^{−1+cε²}. Tangential regularity is C^N |
| exact homothety | on N, and in the SR interior ([VV] 3.2, cited there). The exterior is only asymptotically homothetic at N |
| asymptotic flatness | holds, by gluing an asymptotically flat cone; future null infinity is incomplete |
| (A2) | fails: naked |

- Every statement above is consistent with it. Theorem 2 applies to C^{1,s} and agrees with their large shear. Proofs of (A2) must use more than C^{1,s}.
- Their footnote (quoted in [Vac] 1.3) ties the loss of regularity to smallness away from the cone. Theorem 2 is a quantitative form of this for C² exteriors.

## 6. Conclusion

6.1 **Conditional theorem.** *Given (A2), every nonflat homothetic vacuum vertex with regular center and smooth N is hidden.*
> **Missing inequality.** *For a nonflat smooth homothetic vertex with regular center, the outgoing shear on some family of cones satisfies ∫½|χ̂|²𝒟 ds > 𝒟′(0) on every generator.* Known: a lower bound 1.098 for sup|χ̂|, from smoothness only, for small data without conformal part. Needed: a bound that uses the center, holds for data of any size, and exceeds the threshold.

6.2 **No candidate counterexample.** The test family has no regular center. A candidate would need an interior with regular center that induces, on N, a drift near 3.2 and χ̂ below the threshold. Confirmation would need a solution of the boundary value problem with converging residual and an exterior that is untrapped up to H. The three searches found none in the class with an axis.

6.3 **M4 and weak censorship.** Route (T) of M4 for exact vertices stays open, now with the inequality in 6.1. Nothing is removed from M4. *Limits:* exactly homothetic vertices only. For echoing vertices (1.2) has an additional derivative along the period, and Theorem 2 was not derived. M4 covers all limit sets.

6.4 **Smallest useful next steps.** (a) Second order of the branch at λ_c: does the drift correction exist? (b) A lower bound of χ̂ from the center: evaluate sup|χ̂| and the integral in 6.1 on g_ε and F(ε,c). (c) The interval 1.73 < λ < 4: early end or trapped.

## 7. Three places where an error is most likely

| place | check | result |
|---|---|---|
| (1.2): signs, the factor of curl Y | Ricci tensor for rotation at two amplitudes; Kasner equator with drift, by hand | both agree. A first version had ½curl Y (constant 1.61). It was corrected with the rotation rate 2 of a tensor at a fixed point |
| Theorem 2, step 1 for the gradient part; step 3 | step 3 norms for ℓ = 2, 3, 5 by quadrature; the curl part of step 1 agrees with [Vac] 5.1 | hold. The gradient part of step 1 is by hand only |
| the numerical claim "trapped" / "untrapped" | unused Einstein equation; flat controls; 2 to 4 resolutions; Proposition 1 | λ = 4, 5, 8, −8 and −2 ≤ λ ≤ 1.726 stable. λ = 3, −5 rejected as unresolved. One code only; "reaches H" means r = 10⁴ to 10⁶ |

**One line: does not close; removes no assumed lemma.**

## 8. Prior work
Short search, 31 December 2026: one web search, two GitHub repository searches, two Zenodo queries (the first returned no usable answer), arXiv 1912.08478 and 2204.09891.
- github.com/OctopusTide/vacuum-naked-singularities (471 pages, AI-generated, README read only): rough perturbations of the outgoing shear of a class of RSR solutions form trapped surfaces. It concerns perturbations of the data on an outgoing cone and not smooth exact vertices.
- github.com/arhamzahid235711/vacuum-naked-singularities (AI-generated, README read only): claims small perturbations of an axisymmetric RSR-type class with complete null infinity.
- An–Zhang and the literature on Fefferman–Graham expansions were not read in this session; the expansion is quoted through [E].
- Not found: the constant in Theorem 2, the test in 2.3. **No claim of novelty.**

## 9. Files (`cone_hidden/`, run inside with `../.venv/bin/python`)
`shear_symbolic.py` (1.2), `gen.py` → `eqs.py` (reduced equations), `ext.py` (evolution, controls, `ext.log`), `thr.py` (`thr.log`), `scan.py` (n = 18, contains false positives, see 2.3), `refine.py` (`refine.jsonl`, trapped spheres), `branch.py` (3.2).

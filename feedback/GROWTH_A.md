# A uniform lower bound for the blueshift, and where the smooth case stops (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, one session, no second reader. Scripts and logs: `growth_a/`.
Labels: PROVED (argument here, from the named inputs), PROOF OUTLINED, CONDITIONAL, REFUTED, NUMERICAL (double precision, no error bounds), OPEN. PROVED does not mean refereed.
Notation of EXIT_ECHO.md ("EE") and SYNTHESIS.md: O = first singular central point, V = its label, C = {v = V} its past cone, r_C = radius on C, t = −log r_C, a = μ/(1−μ), μ = 2m/r, h = ∂_r(rφ), θ = r∂_rφ, w = r∂_rh, γ(t) = ∫a_C dt, b = t − γ, D(t) = sup_{t′≤t}[½(t−t′) − (b(t)−b(t′))]. P_R = untrapped singular data with V ≤ R. A = the universal bound of a for v ≤ V. "Order β" always refers to f = rφ_v (equivalently to h). So f in C^{0,β} means φ in C^{1,β}.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | **The smooth exit lemma is not proved.** Smooth generic weak censorship stays open. | OPEN |
| 1.2 | **Theorem 1 (quiet phases have bounded length).** There are universal ω₁, L > 0: at a first singular point of smooth data, a_C cannot stay below ω₁ on an interval [s,s+L] that starts at a late time s with D(s) = 0. | PROVED (Section 3) |
| 1.3 | **Theorem 2 (linear blueshift).** There is a universal m₀ > 0 with liminf γ(t)/t ≥ m₀ at every first singular point of smooth data. So ∂_vr on C is at most r_C^{m₀−o(1)}. Claim A gave only limsup a_C ≥ a_*. | PROVED (Section 4) |
| 1.4 | **Theorem 3 (weak censorship in low Hölder classes).** Let 0 < β < m₀/(1−m₀). In the space of data f that are locally in the closure of smooth functions in C^{0,β}, the untrapped singular data are meager, and null infinity is complete for a residual set of data. The same holds for local W^{1,q} with 1−1/q < m₀/(1−m₀). | PROVED from 1.3 and the inputs of SYNTHESIS.md Theorem C (Section 5) |
| 1.5 | **Theorem 4 (one explicit direction).** Let f be smooth, f in P_R, and 0 < p < m₀/(8(1+5m₀)). For every λ ≠ 0 the datum f + λ(v−V)₊^pχ has trapped spheres that accumulate at O. | PROVED from 1.3 and Christodoulou 1999, Theorems 2.1 and 3.1. No preprint is used (Section 5) |
| 1.6 | **Theorem 5 (counterexample).** There is an open set of smooth data, in C^k, k ≥ 3, whose first singular point satisfies claim A, Theorem 2, a uniform blueshift gap, and smoothness across C, and for which **no** interior perturbation grows, except the shift of the singular point. The exact growth rates are 1 (the shift) and −4n/3, n ≥ 1. | PROVED from EE Section 2 (Section 6) |
| 1.7 | So the requested estimate is **false** in the form "claim A, blueshift along C, and smoothness up to C give a growing interior perturbation". A proof must use the absence of trapped spheres *outside* C. | REFUTED, by 1.6 |

1.8 **Plain meaning.** A smooth singularity cannot be quiet for long: along its light cone the waves are compressed at a fixed minimum rate. Because of this rate, a slightly rough small disturbance just outside the cone always destroys the naked singularity. So censorship holds for typical data in a class of slightly rough waves, and these waves are smoother than in Christodoulou's class. For smooth disturbances the same method does not work. We also give an exact example that shows why: near an ordinary black hole center, every smooth change dies out.

1.9 **What changed in the state of knowledge.** PRIOR_WORK_5.md 1.4 lists "a theorem for a whole class C^{0,β}, any β > 0" as not found in either direction. Theorem 3 is such a statement, for the closure of smooth data. Two new web searches in this session found no such theorem. This is not a complete search. I claim no novelty.

## 2. Which step of Christodoulou 1999 needs non-smooth perturbations

2.1 *His argument* (read again, Sections 2 to 4). On C, θ_C(t) = e^{γ(t)}(θ_C(0) − I(t)), with I fixed by the interior.
- *First theorem (2.1).* If θ_C(0) ≠ lim I, then θ_C grows like e^{γ}, and trapped spheres form. His perturbation f₁ has f₁ = 0 for v < V and f₁(V+) = 1. **This is a jump at the foot of C.** A continuous perturbation with fixed interior has f₁(V+) = 0.
- *Second theorem (3.1).* If θ_C(0) = lim I, then trapped spheres form when, along a sequence, the mean square h̃(s) of the profile minus its foot value on [0,s] is much larger than g(s) = e^{−γ(t)/4} at s = e^{−t−5γ(t)}. His f₂ has mean square exactly at (or above) g. **f₂ depends on the datum, through γ, and it has no guaranteed Hölder order.** If γ grows slowly, f₂ ~ e^{−γ/8} tends to 0 more slowly than every power of s.

2.2 *What replaces the non-smooth perturbation?*

| candidate | what must be true for it | verdict |
|---|---|---|
| a bump of order β at the foot | the bump, h^β, is larger than e^{−γ(t)} when its width reaches relative size 1, that is at b(t) = log(1/h). So γ(t) − βb(t) → ∞ along a sequence | true for all smooth singular data if β < m₀/(1−m₀) (Theorem 2). This is Theorem 3 |
| a smooth bump at the foot (order β for all β) | γ − βb → ∞ for every β, that is mean blueshift 1 | false for every datum with a linear gap: K = 1/3 has γ − βb = (1−2β)t/3 |
| claim A and smoothness only, any interior bump | – | REFUTED (Theorem 5) |

2.3 *If the smooth version held, what would follow?* At K = 1/3 a smooth perturbation of size p would become of order one in time O(log 1/p). Then ordinary black hole centers would not be stable. Theorem 5 shows that they are.

## 3. Theorem 1: quiet phases have bounded length

3.1 **Lemma 1 (smallness on one cone is enough) [PROVED; input: Christodoulou 1993, small variation].** There is a universal ε₀ > 0. Let the solution be smooth for v ≤ V before O. If on one outgoing cone u₀ before O, 𝓔(u₀) := sup_{0<r≤r_C}abs(w) < ε₀, then O is not singular.
*Proof.* Use t as time and t₀ = t(u₀).
- *Bounds on a cone.* θ = r^{−1}∫₀^rw dr′, so abs(θ) ≤ 𝓔. Also 2m ≤ ∫θ²dr, so a ≤ 2𝓔². By EE (3.1), dw/d log r = (1−2a)w − 𝒮 on ingoing rays, abs(𝒮) ≤ 8𝓔³.
- *Decay.* On each ray v ≤ V, −d log r/dt = W = exp∫_σ^0(1−a) ≥ 1. So log r falls by at least t−t₀. With G(t) = sup_{t₀≤s≤t}e^{(s−t₀)/2}𝓔(s) this gives G ≤ 𝓔(t₀) + CG³. (In the source term use exp(−(1−δ)Δ) ≤ exp(−Δ/2)·exp(−(½−δ)Δ), Δ = fall of log r. The first factor is at most e^{−(t−t′)/2}, and the second is integrable in Δ, for every size of W.) So 𝓔(t) ≤ 2𝓔(t₀)e^{−(t−t₀)/2} for all t ≥ t₀.
- *Better decay at the center.* M(t) = sup r^{−1/2}abs(w) is finite at t₀, because h is smooth. The equation for r^{−1/2}w has the factor ½−2a and a source at most C𝓔²M. So M(t) ≤ 2M(t₀).
- *End.* ∫₀^{r_C}abs(∂_rh)dr ≤ ∫M r^{−1/2}dr ≤ 4M(t₀)r_C^{1/2} → 0. Take one late cone. h is smooth there, so the variation is also small on [0,(1+η)r_C] for some η > 0. Continue h by a constant. By the 1993 theorem this solution is regular for all time. It agrees with the original one near O by domain of dependence. ∎
- No constant depends on how small the inner scales are. M(t₀) can be arbitrarily large. EXIT_SMALL.md 8.3 lists the missing universal bound for ∂_rj near the center as the reason why it could not bound the length of a quiet phase. Lemma 1 shows that this bound is not needed.

3.2 **Theorem 1 [PROVED; inputs: NOLIMIT.md 3.1; DRIFT.md Theorem 1 (so the 1991 criterion); EE Theorem 1 for sequences; Lemma 1].** *There are universal ω₁ in (0,½) and L ≥ 1. Let O be a first singular point of smooth data. There is T(data) such that for every s ≥ T(data) with D(s) = 0, sup_{[s,s+L]}a_C > ω₁.*

*Proof.* Suppose not. For each n there are data, a point O_n, and s_n ≥ T(data_n) with D(s_n) = 0 and a_C ≤ 1/n on J_n = [s_n,s_n+n]. T(data) is the time in DRIFT.md Theorem 1 for c = ½ and one fixed m ≥ 2(A+3).
1. *Lag.* Where D > 0, D′ = a_C − ½ < 0. So D = 0 on J_n.
2. *Collar.* So abs(∂_σ^jθ) ≤ B for j ≤ 2, −d ≤ σ ≤ 0, t in J_n, with universal B, d. The mass increases with r, so μ ≤ μ_Cr_C/r. From a_σ = (1+a)(θ²−a), ∫θ²dσ ≤ log(1+a_C) + ∫a → 0 in the collar. By interpolation θ → 0 and θ_σ → 0 there. So w = θ_σ + θ → 0, uniformly for t in J_n.
3. *Radii r ≥ ηr_C.* Here a → 0. Followed backward, such a ray is in the collar after a time at most ℓ(η), since d log(r/r_C)/dt = 1−W and W−1 has a positive lower bound for σ ≤ −d. φ_C changes by o(1) in this time, because ∫ζ_C² = ∫a_C − [log(1+a_C)] → 0 and φ_C′ = −θ_C − ζ_C up to sign. ∫θ²dσ → 0 gives φ − φ_C → 0. dh/d log r = −aθ is linear in h − φ. So h − φ_C → 0, θ → 0, and then w → 0 by EE (3.1). So sup q → 0 on r ≥ ηr_C, t in [s_n+ℓ(η),s_n+n], with q = max(a,abs(θ),abs(w)). Choose η_n → 0 slowly, with ℓ(η_n) ≤ √n. Then sup q → 0 on r ≥ η_nr_C, t in J_n′ = [s_n+√n,s_n+n].
4. *No core.* Fix the ε of EE Theorem 1, reduced so that ε < ε₀. *Claim:* for large n, q < ε on the whole cone, for t in [s_n+√n+1,s_n+n]. If not, there is a cone in this range with ρ_* > 0, and ρ_* ≤ η_nr_C in J_n′. The selection of EE Theorem 1, step 1, goes backward by a total displacement at most CK(η_n)^{1−ε}r_C, with time normalized at radius r_C/2. For K = K_n → ∞ slowly this is o(r_C). So it stays in J_n′. Steps 2 to 7 there give a nonzero limit that must be zero. (These steps use only NOLIMIT.md 3.1.) Contradiction.
5. So 𝓔 < ε₀ on one cone. By Lemma 1, O_n is not singular. Contradiction. ∎

3.3 **Remarks.**
- Data with φ in C¹ only are not covered: T(data) and the collar need m derivatives, m ≥ 2(A+3).
- ω₁ and L are not explicit. The proof uses compactness.
- With general lag the statement is: a phase with a_C ≤ ω₁ that starts at s has length at most D(s)/(½−ω₁) + L. (D falls at least at the rate ½−ω₁ until it is 0. Then Theorem 1 applies.) This replaces "not proved" in EXIT_SMALL.md 8.3.

## 4. Theorem 2: the blueshift grows linearly

**Theorem 2 [PROVED; input Theorem 1, NOLIMIT.md 3.1].** *There is a universal m₀ > 0 such that liminf_{t→∞}γ(t)/t ≥ m₀ at every first singular point of smooth data.*

*Proof.* Let T = T(data), t > T, Γ = γ(t) − γ(T).
1. *Each quiet time is followed by a gain.* Let D(s) = 0, s ≥ T+1. By Theorem 1 there is s′ in [s,s+L] with a_C(s′) > ω₁. On C, a_C′ = (1+a_C)(a_C−ζ_C²) ≤ A(1+A). So a_C ≥ ω₁/2 on [s′−δ₀,s′], δ₀ = min(1,ω₁/(2A(1+A))). So ∫_{s−δ₀}^{s+L}a_C ≥ g₁ := δ₀ω₁/2.
2. *Times with D = 0.* Let s₁ be the first such time after T+1, and s_{i+1} the first one after s_i+L+δ₀. The intervals [s_i−δ₀,s_i+L] are disjoint, and the intervals [s_i,s_i+L+δ₀] cover these times. So abs({D = 0} ∩ [T+1,t]) ≤ (L+δ₀)(Γ/g₁+2).
3. *Times with D > 0.* D ≥ 0 is absolutely continuous, D′ = a_C−½ where D > 0, and D′ = 0 almost everywhere on {D = 0}. Integrate: ½abs({D > 0} ∩ [T,t]) ≤ Γ + D(T).
4. Add: t − T ≤ (2 + (L+δ₀)/g₁)Γ + C(data). So m₀ = (2+(L+δ₀)/g₁)^{−1}. ∎

4.1 **Consequences for smooth first singular points.**
- b(t) ≤ (1−m₀+o(1))t, and ∂_vr ≤ r_C^{m₀−o(1)} on C.
- So γ is unbounded. This part does not need arXiv:2612.33501 for smooth data.
- *Amplification at order β.* γ − βb ≥ (m₀ − β(1−m₀) − o(1))t. **This is a lower bound for growth, uniform in time and in the datum, for one perturbation of the outgoing derivative.** The perturbation has order β < m₀/(1−m₀). It is not smooth.

4.2 **Upper bound for m₀.** m₀ ≤ 1/3, by Theorem 5. So the range in Theorem 3 is inside β < 1/2.

4.3 **Tests.**
- *k-family.* γ/t = K can be arbitrarily small. These data are rough at C, with order e = K/(1−K). No conflict. For fixed β the members in the closure class have e > β, so γ − βb = (1−K)(e−β)t → ∞, as Theorem 3 needs.
- *Published open sets.* Zheng (2605.16235) claims open sets of naked data in the *full* Hölder class of order e. Smooth functions are not dense there, and Theorem 3 does not apply. No conflict.
- *Two threshold lines* (`bump.py`, 801 and 1601 rays, NUMERICAL). Smallest mean of a_C over windows of length 1, 2, 3.44, 5: pulse 0.32, 0.33, 0.37, 0.38; pair 0.26, 0.33, 0.36, 0.38. Longest interval with a_C < 0.2: 0.06. These data approach one known echoing solution, so they do not test uniformity over all data.

## 5. Theorems 3 and 4

5.1 **Theorem 4 [PROVED; inputs Theorem 2; Christodoulou 1999, Theorems 2.1, 3.1].** *Let f be smooth and in P_R, V its label, m₀ as above, 0 < p < p₀ := m₀/(8(1+5m₀)), χ a smooth cutoff with χ = 1 near V. For each λ ≠ 0, f_λ = f + λ(v−V)₊^pχ has trapped spheres that accumulate at O.*
*Proof.* The interior, γ, and I are those of f. γ is unbounded. f has no trapped spheres near O, so Theorem 2.1 gives I(t) → θ_C(0). The foot value does not change, since p > 0. The function (v−V)₊^p is absolutely continuous, so the data are of bounded variation. The mean square of Theorem 3.1 satisfies h̃(s) ≥ cλ²s^{2p}, since f is Lipschitz and p < 1. At s = e^{−t−5γ},
 log(s^{2p}/g(s)) = γ/4 − 2p(t+5γ) ≥ γ·(¼ − 10p − 2p/m) for each m < m₀ and late t.
For p < p₀ and m close to m₀ the factor is positive. So h̃/g → ∞, and Theorem 3.1 applies. ∎
- The direction depends on f only through the number V. Christodoulou's f₂ depends on the whole function γ.
- *Consequence.* Every smooth f in P_R is a limit, in C^{0,β} for each β < p₀ (φ in C^{1,β}), of data with trapped spheres, so of data outside ∪P_R.

5.2 **Theorem 3 [PROVED; inputs Theorem 2; Theorems 12, 14.2, 18, 20.4 of the other body (so arXiv:2612.33501); SYNTHESIS.md Lemmas 1, 2, Theorem A].** *Let 0 < β < e₀ := m₀/(1−m₀). Let Y_β be the set of f in X that are locally in the closure of smooth functions in C^{0,β}, with the joint topology (or X ∩ W^{1,q}_loc, β = 1−1/q). Then each P_R ∩ Y_β is closed and nowhere dense in Y_β. Null infinity is complete for a residual set of data.*
*Proof.*
1. P_R ∩ Y_β is closed (Lemma 2). Suppose that it contains a ball. Smooth data are dense in Y_β (cut off at 0 and ∞, then mollify). So the ball contains a smooth f, with label V ≤ R.
2. For a fixed smooth bump η and small c₀, all f + c₀h^β(v/V)η((v−V)/(2h)) are in the ball for small h. In C^{0,β} the change has size Cc₀. In X it has size O(h^β). In W^{1,q} it has size Cc₀.
3. These data have the past of f and are untrapped, because they are in P_R. By Theorem 2, G = γ+O(1) → ∞. So Theorem 12 applies, as in SYNTHESIS.md 5.1 (i), and gives γ ≤ β·max_{s≤t}b(s) + C log(2+t).
4. By 4.1, max b ≤ (1−m)t + C and γ ≥ mt − C for each m < m₀. So m ≤ β(1−m). For m near m₀ this contradicts β < e₀.
5. SYNTHESIS.md Theorem A gives the rest. ∎
- For β < p₀ steps 2 to 4 can be replaced by Theorem 4. Then Theorem 12 is not needed.
- *Relation to earlier work.* Christodoulou 1999: BV. The other body, Theorem 20: open and dense in X. Theorem 23 there: in W^{1,q}, generic incomplete data have large μ again and again. Theorem 14 there: naked data are exceptional *if* γ grows faster than β/(1+β)·t; its last line says "The proof supplies no positive lower bound". Theorem 2 supplies it.
- *Not claimed.* Full Hölder spaces, a measure-type statement, or an explicit β.

5.3 **How far this method can go.** Let e_* = inf over smooth f in ∪P_R of limsup(γ/max_{s≤t}b). Then step 4 works for all β < e_*. For data that approach the first echoing solution, γ/b → 0.63. So the method cannot reach f in C¹, if such data exist (published for that solution: existence of the interior).

5.4 **Numerical test of the border** (`bump.py`). Datum at relative distance 1e−13 below threshold, bump ±0.3h^βη, widths h = 10^{−1} to 10^{−4.5}, 801 and 1601 rays. "Trapped" needs the constraint check of `refcode`.

| β | trapped sphere found (both lines, 1601 rays) |
|---|---|
| 0, 0.2 | yes, for both signs, at two or more widths |
| 0.4 | yes: + sign at two or three widths; − sign at one width |
| 0.8, 1.5 | not found at any width |

 This agrees with a border at 0.63. *Limits:* for h ≤ 10^{−2.5} to 10^{−3} all runs are unresolved (no verdict), at both resolutions. Runs with no trapped sphere are also "unresolved", not "regular". So the rows 0.8 and 1.5 are only absence of a finding. The test does not check the limit h → 0.

## 6. Theorem 5: no estimate that uses only the interior can work

6.1 **The background.** The smooth self-similar interior with K = 1/3 is the flat homogeneous universe with a massless scalar field: metric α(η)²(−dη² + dR² + R²dΩ²), α² = abs(η), η < 0, φ = ±(√3/2)log abs(η) + const. O is (η,R) = (0,0), and C is R = −η. On C, μ = (R/2η)² = 1/4, so a_C = 1/3, κ = 1/3, e = 1/2.

6.2 **Proposition 1 (exact spectrum) [PROVED].** *Linearize in spherical symmetry at this background, modulo constants of φ. The modes e^{ΛT}ψ(x) that are smooth at the center and across C have Λ = 1 (shift of O), and Λ = −4n/3, n ≥ 1. There is no other one.*
*Proof.*
1. *Gauge-invariant quantity.* On the background the surfaces φ = const are flat. So the linearized scalar curvature of the surfaces φ = const is gauge invariant. In the gauge δφ = 0 it is −4𝒰/α², 𝒰 = Δℛ, where α²e^{2ℛ}δ_ij is the spatial metric. ℛ is defined up to a function of η, and 𝒰 has no ambiguity. The standard quadratic action is ∫α²(ℛ_η² − abs(∇ℛ)²) times a constant, because φ̇²/H² is constant. With α² = abs(η):
 (6.1) 𝒰_ηη + 𝒰_η/η = Δ𝒰.
2. *Homogeneous solutions.* T = −log(proper time to O) = −(3/2)log abs(η) + const. A mode of rate Λ has ℛ of degree d = −3Λ/2 in (η,R), up to a function of η, and 𝒰 of degree d′ = d−2. (α^{−2}𝒰 has degree d−3, and a curvature has the scaling weight e^{2T} = abs(η)^{−3}.) For Λ = 0 an additional constant drift of φ changes ℛ only by a function of η. So 𝒰 = abs(η)^{d′}F(z), z = R²/η², and (6.1) becomes the hypergeometric equation. Regularity at the center gives
 F = ₂F₁(−d′/2, −d′/2; 3/2; z).
3. *Smoothness at C (z = 1).* The exponents there are 0 and ρ = 3/2+d′. The coefficient of the singular part is a nonzero multiple of 1/Γ(−d′/2)². (If ρ is an integer, the singular part has a logarithm or a pole, with the same factor.) So F is smooth at z = 1 only if d′/2 = n′ is an integer ≥ 0. Then F is a polynomial, and Λ = −2(2n′+2)/3 = −4(n′+1)/3.
4. *𝒰 = 0.* Then the surfaces φ = const stay flat, and ℛ depends on η only. After a change R → s(η)R, the constraints leave only homogeneous, isotropic, flat perturbations. The equations α³φ̇ = const and 3H² = φ̇² have one solution up to a shift of time, a scaling of R, and a constant of φ. So only the shift of O remains, Λ = 1. ∎
- *Check.* `frw.py` verifies the recursion and the first modes by algebra (ℛ = η²+⅔R², η⁴+(8/3)R²η²+(8/15)R⁴, …). The independent matrix computation `exit_echo/ss_spectrum.log` gives 1, 0, −1.3299, −2.63 at N = 52. Exact: 1, 0 (constants), −4/3, −8/3.

6.3 **Theorem 5 [PROVED; inputs: Proposition 1; EE Lemma 2.1 and Addendum in 2.4, refereed as correct].** *Let k ≥ 3. There is a nonempty set 𝒪 of smooth asymptotically flat data, open in C^k on compact sets, such that for each f in 𝒪:*
- *(i) the first singular point O_f is central, V(f) is continuous on 𝒪, and the rescaled interior converges in C^k to the state 6.1 (up to a constant), exponentially in T, center included and across C;*
- *(ii) a_C → 1/3, γ/t → 1/3, b/t → 2/3, D_{1/2} → 0;*
- *(iii) for f₁, f₂ in 𝒪, the states rescaled about their own singular points differ by O(e^{−νT}) modulo constants. So no perturbation grows, except by the shift of O.*

*Proof.* e = 1/2 < k−2. By Lemma 2.1, modes in C^k with rate Λ ≥ 0 are smooth. By Proposition 1 the only one is E_tr. The state is stationary modulo constants, so ∂_T𝔅 is a constant. So the Addendum applies: each state in a small C^k tube has a choice of u_* for which the orbit converges exponentially. Hypotheses (B1): κ = 1/3. (B2): rays inside R = −η reach the center before O. *Data:* take a cone of the state 6.1 on a ball slightly larger than its past cone, and continue it smoothly to a datum in X. The evolution to a later cone is continuous in C^k. So an open set of data enters the tube. (ii) follows from (i). ∎
- By LIMITS.md Theorem 3, trapped spheres accumulate at O_f. So 𝒪 consists of black hole data, not of naked data. Theorem 5 is not a counterexample to weak censorship.
- This proves the "open set" that ANALYTIC.md 3.5 and LIMITS.md 4.6 had only as NUMERICAL.

6.4 **Consequence [PROVED].** Let (S) be a statement of the form: *"if the solution on v ≤ V is smooth across C and satisfies 𝓗, then some smooth interior perturbation grows without bound, not only by a shift of O."* If 𝓗 holds on 𝒪, then (S) is false. This includes all of these 𝓗: claim A; Theorem 2; the uniform gap; infinite blueshift; strong field; smooth collar with universal bounds; nonflat limits.
- So the missing estimate must use that no trapped sphere exists outside C. For smooth data the exterior near C is determined by the interior jets (SMOOTHNOISE.md Proposition 1). So the condition is a condition on the interior: by DRIFT.md Theorem 5, the cone data must deviate from each constant state by a fixed amount on each window of fixed length.
- **The time dependence of the cone data is the only known property that separates naked from trapped smooth interiors.** A proof has to convert it into a growing direction.

## 7. The smooth case: first failing line

7.1 *The direct effect of a smooth perturbation always decays.* Take a perturbation in the collar with ∂_σ^jθ of size p. By LIMITS.md (3.1), ∂_σ^jθ has the propagator exp(γ − jb), up to small rates. With a gap b ≥ ct this decays for j > (1−c)/c. So a lower bound for the growth of a smooth perturbation cannot come from the blueshift along C. It can come only from the integral terms (averages over the cone) in EE (2.2). For echoing solutions this is the discrete spectrum. No sign or lower bound is known for these terms.

7.2 **First failing line for the smooth exit lemma.** "Let ψ be the linear response to a perturbation supported in v < V. Then its part that is not a shift of O has norm at least c·e^{νt} at a sequence of late times, c, ν > 0." With hypotheses on v ≤ V that hold for K = 1/3: REFUTED. With the hypothesis "naked": OPEN.

7.3 **Both questions for the estimate in 7.2 under "naked".**
- *What must be true for it?* Every smooth naked echoing solution has a physical growing mode, and no smooth naked history is stable. This is equivalent in strength to the echoing part of smooth censorship (EE 7.4, conditional there).
- *If it holds, does the exit lemma follow?* Not alone. The perturbed solution leaves the old history, but it could form another naked singularity. One also needs the outcome of the departure (EE (U₊)), or a normal growing direction as in EE (NH).

7.4 **What Theorem 2 adds to the smooth case.** In alternative (2) of SYNTHESIS.md Theorem F, γ is now bounded on both sides: m₀t − o(t) ≤ γ(t) ≤ (k/(k+1))t + C log t at the times where b has a new maximum of linear size, and γ ≥ (m₀−o(1))t at all times. Remaining cases (i), (ii), (iii) of REVIEW_EXIT.md 9.2 stay open.

## 8. What this implies for weak censorship in this model

| class of f = rφ_v | result | source |
|---|---|---|
| BV | exceptional data have good two-parameter families | Christodoulou 1999 |
| absolutely continuous | open dense set of good data | other body, Theorem 20; preprints |
| closure of smooth data in C^{0,β}, W^{1,q}, 0 < β < e₀ | **residual set of good data** | Theorem 3 |
| closure of smooth data in C^{0,β}, e₀ ≤ β < 1; C^k, k ≥ 1; C^∞ | OPEN | – |
| full C^{0,β}, small β | open sets of naked data are claimed | Zheng 2605.16235; disputed in SZ_CONFLICT.md |

 By SYNTHESIS.md Theorem B, smooth genericity would imply all rows for closures of smooth data. Theorem 3 is the first of these consequences that is proved for a positive Hölder order in this project.

## 9. Attack on my own proof

- 9.1 *Lemma 1.* It needs 𝓔 small up to r = r_C on one cone. Rays outside C are used only through smoothness on one late cone. It holds for each datum separately. I see no gap.
- 9.2 *Theorem 1, step 4.* This is the main risk. EE Theorem 1 is stated "uniformly for sequences", and its referee accepted it. The use here has a start time that moves with n. I checked that the backward selection stays in the window.
- 9.3 *Theorem 1, step 2.* The collar constants of DRIFT.md Theorem 1 must be universal after T(data), for one fixed m. That is how it is stated. REVIEW_EXIT.md read this theorem and did not derive it again.
- 9.4 *Theorem 2, step 3.* D is a running supremum from a fixed start. Its value D(T) enters only the constant.
- 9.5 *Theorem 3.* Theorem 12 is used for two members of P_R, not of the incomplete data. This is the same use as in SYNTHESIS.md Theorem C. An error there affects Theorem 3 for p₀ ≤ β < e₀, but not Theorem 4.
- 9.6 *Theorem 3 needs smooth f, although Y_β contains rough data.* Rough data of P_R can have small γ. They are harmless, because the ball contains a smooth member.
- 9.7 *Proposition 1.* The action for ℛ is quoted from standard cosmological perturbation theory [memory]. The agreement of three rates with an independent code supports it.

## 10. Probabilities (my judgment)

| statement | probability |
|---|---|
| Lemma 1 | 94 % |
| Theorem 1, given its inputs | 85 % |
| Theorem 2, given Theorem 1 | 95 % |
| Theorem 4, given Theorem 2 and the quoted 1999 theorems | 92 % |
| Theorem 3, given all inputs | 80 % |
| Proposition 1 / Theorem 5, given EE Section 2 | 94 % / 88 % |
| Theorems 1 to 4 with all inputs verified by a referee | 65 % |
| the smooth exit lemma proved in two years by these methods | 3 % (unchanged) |

## 11. What to check first

Theorem 1, steps 3 and 4. Then DRIFT.md Theorem 1 (universal constants). Then the translation of coordinates in Theorem 4 (his s, f₂, and g).
*Not checked by me:* the 1991 and 1993 theorems, the proofs of Theorems 2.1 and 3.1 of 1999 (statements read), arXiv:2612.33501. Theorem 12 of the other body was read, not derived again.

## 12. Files (`growth_a/`)

`frw.py`, `frw.log` (6.1, 6.2; run with `../.venv/bin/python`). `bump.py`, `bump.log` (4.3, 5.4; after `source ../refcode/env.sh`, `$PY bump.py`, 90 s).

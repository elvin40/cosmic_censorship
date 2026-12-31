# Explicit amplitude ranges: regular below s₋(h), not regular above s₊(h) (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, data s·h on the cone [0,R], h = ∂_r(rφ). One author, no second reader. Scripts and logs: `range/`.
Labels: PROVED (all steps are here or in a cited section). PROVED* = the inequality is proved, and its numbers were evaluated by computer in double precision with a margin, not in interval arithmetic. NUMERICAL, CONDITIONAL, CITED, CLAIMED (unrefereed, other effort), OPEN.

Notation of ORDER2.md: λ = ∂_v r, ν = −∂_y r, μ = 2m/r, N = 1−μ, a = μ/N, θ = h − φ, M = 2m, K = −log λ. A(v) = ∫₀^v θ²dr/r on the initial cone, for s = 1. "Regular" = all rays of [0,R] arrive at a regular center and K is bounded. s* = numerical threshold. A regular solution has no sphere with λ ≤ 0: λ does not increase along an ingoing ray, and λ > 0 at a regular center.

## 1. Results

1.1 **Theorem.** Let h ∈ C¹([0,R]) be nonconstant. Put
- s₋(h) = the larger of 2/(R·sup abs(h′)) and s_maj(h), the largest amplitude for which the majorant system of 2.3 has a finite solution,
- s₊(h) = the smallest amplitude above which criterion (T), (M), or (U) of Section 3 holds for every larger amplitude.

Then 0 < s₋ < s₊ < ∞, and
- (i) for 0 ≤ s ≤ s₋ the solution is regular. For 0 ≤ s ≤ 0.85/(R·sup abs(h′)) the blueshift K(R,R) at the last ray is strictly increasing in s;
- (ii) for every s ≥ s₊ the solution is **not regular**. If in addition the data s·h on [0,r₁] satisfy (i), where r₁ is the inner sphere of criterion (T), then a **trapped sphere forms**;
- (iii) so an amplitude that disperses above an amplitude that does not disperse can only lie in (s₋, s₊).

1.2 **A closed upper bound.** With g₀ = 1.62·10⁻⁴:
 s₊(h)² ≤ 9.42 / sup_{0<v≤R}[A(v) − A((1 − 8.1·10⁻⁵)v)]. This is finite for **every** nonconstant h.

1.3 **Status.**

| part | status |
|---|---|
| Regular for s·R·sup abs(h′) ≤ 2 (before: 0.85) | PROVED, interval arithmetic |
| Regular for s ≤ s_maj(h) | PROVED* |
| Strictly increasing blueshift for s·R·sup abs(h′) ≤ 0.85 | PROVED* (ORDER2.md Theorem A, not improved here) |
| (T): sharper form of the An–Tan constant | PROVED |
| (M), (U): not regular if 1 − 2m/r < 1.62·10⁻⁴ at one sphere of the initial cone | PROVED* |
| Trapped sphere for **every** s above an explicit value, profiles that are constant near the center | PROVED* |
| Trapped sphere for every large s, general h | OPEN. Not regular is proved; a naked singularity is not excluded |
| h = c + A·v^p: regular amplitudes form one interval [0,s_*), trapped amplitudes are closed under increase | PROVED (3.6). **No second window for these data** |

1.4 **What part (i) does not say.** The regular range and the monotone range are different. The range of proved monotonicity is 1.7 to 10 times shorter than s₋. Part (iii) does not use monotonicity.

1.5 **Table** (R and profiles in 4.1). All entries are divided by s*.

| profile | s* | monotone K | s₋ | s₊, not regular | s₊, trapped sphere | s₊/s₋ |
|---|---|---|---|---|---|---|
| h = v | 2.9708 | 0.286 | **0.673** | 52.8; not needed, see 3.6 | not reached on the initial cone | – |
| Gaussian pulse | 1.12845 | 0.082 | **0.425** | **3.09** | 3.35 | 7.3 |
| two opposite pulses | 1.20094 | 0.060 | **0.396** | **4.08** | 4.33 | 10.3 |
| wave packet | 0.82578 | 0.058 | **0.334** | **4.16 to 11.2, and from 15.5 on** | 17.7 | 46 (12.5 without the gap) |
| smooth step | 1.45478 | 0.058 | **0.576** | **2.17** | 2.30 | 3.8 |

- For the wave packet, no criterion holds for s/s* in (11.2, 15.5). The best ratio there is 0.995 of the needed value. So a second window is not excluded there.
- "Trapped sphere" was checked up to 60 s*. For all larger s it is proved only after a small change of the data near the center (3.5).
- s* is NUMERICAL. The other amplitudes do not depend on it.

1.6 **Plain meaning.** For a given wave shape we can now write down two amplitudes. Below the first one the wave always disperses. Above the second one it never disperses. All surprises must lie between them, and for typical shapes this gap is a factor of 4 to 13. Before this work, the lower amplitude was 2 to 10 times smaller, and we had no upper amplitude that covers all larger ones.

## 2. Lower end

2.1 **Slope equation** (ORDER2.md (5.2)). With p = ∂_rh, a = μ/N, K_y = aν/r, and Cg = ν(1+a):
 (2.1) p_y = (ν/r)·[2a·p − 3a·θ/r + (1+a)θ³/r].

2.2 **Theorem 1 [PROVED].** If R·sup abs(h′) ≤ 2, the solution is regular.

*Proof.* Let P(y) = max abs(p) on the cone, r₁ its last radius, X = P²r₁².
- Take a point at radius r with p = P (the case p = −P is the same). Put η = 2θ/(Pr) ∈ [−1,1] and x = P²r². Then (2.1) is p_y = (ν/r)P·[(2 − 3η/2)a + xη³(1+a)/8].
- *Largest a for given η.* a = 1/N − 1, and N = r^{−1}∫₀^r exp(−∫_ρ^rθ²dr′/r′)dρ. So a increases with abs(θ). Since rθ = ∫₀^rρp dρ, we have ρ·abs(θ(ρ)) ≤ P·min(ρ²/2, abs(η)r²/2 + (r²−ρ²)/2). Insert this bound at every ρ. This gives a ≤ a(x,abs(η)), one explicit integral.
- Let Γ(x) be the maximum over η of the bracket with a(x,abs(η)). (The coefficient of a is positive for x ≤ 4.) So P_y ≤ (ν/r)PΓ(P²r²).
- `gamma_iv.py` (interval arithmetic, outward rounding, 160 cells in ρ, 40 in η) shows Γ(x)·(X/x)^{1/2} ≤ 0.966 for 0 < x ≤ X = 4. For x ≤ 0.05 it follows from a ≤ e^{x/12} − 1.
- The same bound holds with a smaller X, because the factor X^{1/2} decreases. ν increases with r. So νΓ(x)/r ≤ 0.966·ν(r₁)/r₁. Since (r₁)_y = −ν(r₁): X_y/X ≤ −2(1−0.966)ν(r₁)/r₁. So X does not increase, and X → 0 at least as fast as r₁^{0.068}.
- Γ(x) ≤ Cx. So log P changes by at most C∫X dr₁/r₁ < ∞, and K = ∫a dr/r is finite. The local theorem continues the solution up to arrival. ∎
- *Limit of the method.* Γ = 1 at R·sup abs(h′) ≈ 2.09, with the maximum at η = 1, which is the linear profile. The first singular linear datum is at 2.97.
- *Test* (`slope_test.py`): 30 random slopes with value 2; the scaled quantity never rises above 2.0008. The excess is the finite-difference error.

2.3 **Theorem 2 (majorant system) [PROVED].** Let H(y,v) ≥ abs(∂_vh) and 𝒦(y,v) ≥ K at fixed labels. The exact equations are K_y = aν/r and
 (2.2) (h_v)_y = K_yh_v − 3K_yλθ/r + λν(1+a)θ³/r².
The last two terms have opposite signs. So abs(h_v)_y ≤ K_yabs(h_v) + max(3K_yabs(θ)/r, ν(1+a)abs(θ)³/r²). All factors are bounded by increasing functions of (H,𝒦), with ℓ = exp(−max 𝒦 on [y,v]):
- r ≤ v−y, r ≥ ℓ(v−y), and abs(p) ≤ Π = max He^𝒦;
- abs(θ(y,v)) ≤ ∫_y^v H(x)(x−y)/(x−y+ℓ(v−x))dx, and abs(θ) ≤ Πr/2;
- a ≤ e^E − 1 with E = r^{−1}∫θ²dr ≤ min(Π²r²/12, r^{−1}∫θ²) (Jensen), and ν ≤ exp∫a dr/r.
If the system with equality and H(0,·) = s·abs(h′) has a finite supersolution up to y = v = R, the solution is regular. The set of such s is an interval [0,s_maj], since the system is increasing in s.
- *Evaluation* (`major.py`): 800 cells. On each cell every factor is replaced by its largest value, and the program checks the supersolution inequality on each time cell. A factor 1+10⁻¹⁰ per step covers rounding. abs(h′) is bounded by samples plus sup abs(h″). The values increase with the number of cells (pulse: 0.443, 0.468, 0.482 at 200, 400, 800), so the limit is higher by about 3 %.

| profile | 2/(R sup abs(h′)) | s_maj used | s₋/s* |
|---|---|---|---|
| h = v | 2.000 | 1.868 | 0.673 |
| pulse | 0.217 | 0.480 | 0.425 |
| pair | 0.170 | 0.475 | 0.396 |
| packet | 0.112 | 0.276 | 0.334 |
| step | 0.200 | 0.838 | 0.576 |

2.4 **Norm.** s_maj uses the position of the slope and not only its maximum. That is why it gains a factor 2.2 to 4.2 on four profiles. It still uses abs(h′), so it loses the cancellation in an oscillating profile (packet).

2.5 **The quantity K₂.** At s* the largest K₂(s·h;[0,v]) over v is 0.368, 0.322, 0.302, 0.369, 0.422 for the five profiles. This number is nearly constant. So a theorem "K₂ ≤ κ₀ for all v implies regular" would give s₋/s* ≈ (κ₀/0.37)^{1/2} for all shapes.
- By ALLORDER.md (3.1), K₂ of a fixed ray decreases along the flow if a certain quartic form is at most E. A small search at weak field (`cstar.py`) needed a constant near 4.2, so κ₀ ≈ 0.2 is the most that this argument could give. NUMERICAL.
- *First failing line:* E ≤ c·sup_vK₂([0,v]) with a good explicit c. The search gives c ≥ 6.4. A chain of simple estimates gave c > 100. Not proved.

## 3. Upper end

3.1 **Criteria in the literature.**
- *Christodoulou 1991*, as quoted in Christodoulou 1999, pp. 192–193 (read there; the 1991 paper was not opened): δ₀ = r₂/r₁ − 1, η₀ = 2(m₂−m₁)/r₂. "Then there are positive constants c₀ ≤ 1/e and c₁ ≥ 1 such that if δ₀ ≤ c₀ and η₀ > c₁δ₀log(1/δ₀), then S₂ intersects an apparent horizon before S₁ reduces to a point on Γ." The constants are not given there.
- *An–Tan, arXiv:2402.16250v2, Theorem A.1* (read with proof): δ₀ ∈ (0,1) and η₀ > 2δ₀/(1+δ₀) + (δ₀/(1+δ₀))log(1/δ₀) imply a marginal or trapped sphere on the ray v₂ before the inner ray reaches its regular center point.
- Both statements need the inner ray to end at the regular center. For a claim about s·h this must be checked, or replaced by the assumption that the solution is regular.
- *An–Chen–He, arXiv:2612.33501, Proposition 3.3* (read with proof): on a regular triangle 1−μ ≥ g_*, a universal constant. No value is given. TWO_PREPRINTS.md found about 5·10⁻⁸ from that proof. 2610.20469 and Theorem 1.1 of 2612.33501 say that a solution with bounded blueshift extends. They are not needed here.

3.2 **Two-ray estimate [PROVED].** Consider ingoing rays 1, 2 with radii r₁ < r₂, untrapped between them. F = ν/N, Z = rφ_y, d = r₂−r₁. Then 2(m_i)_y = −Z_i²/F_i, F_v = Fϑ²/(rλ) with ϑ = rφ_v, and Z₂ − Z₁ = ±∫νϑ/r dv.
- (3.1) (Z₂−Z₁)² ≤ (F₂−F₁)·∫νNλ/r dv ≤ (F₂−F₁)ν₂log(r₂/r₁). (Cauchy–Schwarz, N ≤ 1, ν increasing in v.)
- d does not increase in y. So r₁ ≥ r₂ − d₀.

3.3 **Criterion (T) [PROVED].** Let t = r₁/r₂ ∈ (1/e, 1). If
 (3.2) 2(m₂−m₁)/r₂ ≥ η_c(t) := (1−t)log(1/(1−t)) + t·log(1/t) + (1−t)log(e−1),
then the rays 1 and 2 cannot both reach a regular center. If the data on [0,r₁] give a regular solution, a trapped sphere forms on ray 2.
- *Proof.* The minimum over Z₁ of −Z₂²/F₂ + Z₁²/F₁ is −(Z₂−Z₁)²/(F₂−F₁). So by (3.1), ξ = M₂−M₁ satisfies dξ/dr₂ ≤ log(r₂/(r₂−d₀)). Integrate from r₂ down to ρ_* = d₀e/(e−1), which is less than r₂ because t > 1/e. The result is ξ(ρ_*) ≥ ρ_* + r₂(ξ₀/r₂ − η_c). So M₂ ≥ r₂ at that place, a contradiction to N > 0.
- *Existence of the strip.* r₁ ≥ d₀/(e−1) > 0 down to ρ_*. With r bounded below and no trapped sphere, the solution continues (standard). At a sphere with N = 0, λ_y < 0 strictly, so λ < 0 on the next cones. ∎
- In An–Tan's variable: η_c = log(1+δ) + (δ/(1+δ))[log(1/δ) + log(e−1)], δ = r₂/r₁ − 1, log(e−1) = 0.541. It is their argument without the step log(1+δ) ≤ δ and with the best end point. The leading coefficient is the same. The threshold is lower by about 10 % at the widths used here, and δ < e−1 is allowed.
- *Effect.* An–Tan's constant gives s₊/s* = 4.16, 6.43, 4.97, 2.44 for the last four profiles. (T) gives 3.09, 4.08, 4.16, 2.17.

3.4 **Criterion (M) and the universal bound (U) [PROVED\*].** (T) loses strength if the inner mass is large. For large s this always occurs. The next estimate keeps the inner mass.
- rν has r-derivative ν/N = F. So F₁d ≤ r₂ν₂ and F₁/F₂ ≤ N₂r₂/d. Put Y = r₂ − M₂ and use r₂ = ρ as time. For β > 0, (3.1) gives
 (3.3) Y_ρ + (1+β)(M₁)_ρ·Y/d ≥ 1 − (1+1/β)log(ρ/(ρ−d₀)).
- d ≥ ρ − r₁⁰ and Y ≥ 0 at the lower end ρ₀. Integrate, with r₂ = 1 at the start, t = r₁/r₂, m₁ = M₁/r₂:
 (3.4) **N₂ ≥ J(t,m₁) := sup_{β,ρ₀}∫_{ρ₀}^1 exp(−(1+β)m₁/(ρ−t))·[1 − (1+1/β)log(ρ/(ρ−1+t))]dρ** on every regular solution.
- (M): if N₂ < J(t,m₁) for one pair of spheres, the solution is not regular. For m₁ = 0 this is (T).
- (U): M₁ ≤ r₁ always. So **on every regular solution 1 − 2m/r ≥ g₀ = sup_tJ(t,t) ≥ 1.62·10⁻⁴** (t = 0.63, lower sums). This is an explicit form of Proposition 3.3 of 2612.33501 for the uncharged field, about 3000 times larger than the value tracked from that proof.
- *Every large amplitude.* On the initial cone N = v^{−1}∫₀^v exp(−s²(A(v)−A(w)))dw. **It decreases in s at each v.** So if (U) excludes s₀, it excludes all s ≥ s₀. For h nonconstant A(v) increases strictly somewhere, and N → 0 at such v. So s₊ < ∞. The bound 1.2 follows from N ≤ exp(−s²(A(v)−A(w))) + (v−w)/v with (v−w)/v = g₀/2. ∎
- *Test* (`mtest.py`): on cones of regular solutions up to 0.99999 s*, J/N₂ ≤ 0.20 and N ≥ 0.47. No contradiction.
- First amplitudes of (U): s/s* = 52.8, 73.8, 87.5, 109.8, 65.6. (M) holds from 4.65, 6.44, 17.1, 2.90 up to these values (not for h = v). (T) was checked in steps of 2 % up to 60 s*. For s in [s_k,s_{k+1}] the program uses M₂(s_k) and M₁(s_{k+1}), so no amplitude is missed. Together this covers all s ≥ s₊.

3.5 **"Trapped at s₀ implies trapped at every s ≥ s₀".**
- *PROVED if h is constant on [0,r₁] and (T) holds at s₀ for the pair (r₁,r₂).* Then m₁ = 0 for all s, the inner solution is flat, and 2m₂/r₂ increases with s. So (T) holds for every s ≥ s₀.
- Example, exact step h = 1_{v>1}: ξ(r) = r − e^{−s²(1−1/r²)/2} − ∫₁^r e^{−s²(ρ^{−2}−r^{−2})/2}dρ. (T) holds from **s = 2.306** on. So this family forms a trapped sphere for every s ≥ 2.306. (Data of bounded variation; the criterion holds there by the source.) PROVED*.
- Replace the last four profiles by h(max(v,ρ)), ρ = 0.25, 0.2, 0.25, 0.4. This changes h by at most 1.6e−4, 8e−4, 1.3e−2, 6e−6. Then a trapped sphere forms for **every** s/s* ≥ 3.30, 4.28, 17.0, 2.31. PROVED*.
- *False in general as a statement on the criterion.* For h′(0) ≠ 0 and s → ∞, all radii with moderate m₁ go to 0 like 1/s, and the profile there is linear. For h = v the largest value of [2(m₂−m₁)/r₂]/η_c on the initial cone is 0.755 for all s. So (T) cannot hold there for large s. The outcome itself is not known to change.

3.6 **Homogeneous profiles [PROVED].** Let h = c + A·v^p on [0,R], p ≥ 1. The constant c has no effect. Scaling v → s^{1/p}v turns the datum s·h on [0,R] into the fixed datum c′ + A·v^p on [0,s^{1/p}R]. A larger amplitude is the same solution on a larger domain. So
- the regular amplitudes form one interval [0,s_*), with s_* < ∞ by (U);
- if a trapped sphere forms for s₀, it forms for every s ≥ s₀.
So there is no second window. For p = 1: s_*R ≤ 157 by (U), and 2 < s_*R. Numerically s_*R = 2.9708.
- *Not proved:* that a trapped sphere forms at all for h = v. Numerically it forms from 1.0005 s* on.

3.7 **The sharp constant claimed in the other effort (CLAIMED, unrefereed).** Source: cosmic_censorship_astra, Lemmas 5, 6, and 11.
- *Claim.* With D = m₂−m₁, d = r₂−r₁, S = log(r₁/(cd)): 2D/d ≤ [√(c+1) + ((1+ε)(S+1/c)/2)^{1/2} + (log(1+1/ε))^{1/2}]² on every untrapped strip down to inner radius cd. The limsup of D/(d·log(1/δ)) is exactly 1/4.
- *My check.* I rederived each line of the proof of Theorem 5 (upper bound) and the continuation argument of 6.2. I found no error. I read the sharpness proof (Lemma 11) but did not check the global construction in its Lemmas 7 to 10.
- *Hypotheses for s·h.* Theorem 6 prescribes smooth data on the inner ray down to radius cd. For cone data from a center this means that the inner ray must reach radius cd before a central singularity forms. It holds if the solution is assumed regular, or if s·h on [0,r₁] is in the range of Section 2.
- *Comparison.* In this normalization Christodoulou's form and An–Tan have leading coefficient 1/2, and the claim halves it. But the lower-order terms are large. Needed value of 2D/d:

| r₁/d | 1 | 3 | 10 | 100 | 10⁴ | 10²⁰ | 10⁴⁰ |
|---|---|---|---|---|---|---|---|
| (T) | 1.93 | 2.79 | 3.89 | 6.15 | 10.8 | 46.6 | 92.6 |
| Theorem 5 | 10.6 | 11.3 | 16.0 | 20.4 | 26.9 | 63.0 | 99.5 |
| largest possible, r₂/d | 2 | 4 | 11 | 101 | 10⁴ | 10²⁰ | 10⁴⁰ |

- **So the explicit bound of Theorem 5 is weaker than (T) for all widths down to d/r₁ = 10⁻⁴⁰. The middle range shrinks by 0 % on all five profiles.** The best pairs have r₁/d between 1.5 and 6.
- *Its idea does help.* The proof uses the changes of λ and of λ/N along each ray. I solved the resulting control problem numerically (`ctrl.py`): the best constant that these ingredients give is 2.69 in place of 2.87 at r₁/d = 3.3, and 2.94 in place of 3.41 at r₁/d = 6. This gives s₊/s* = **2.80, 3.70, 3.55, 1.96** (pulse, pair, packet, step). The packet gap shrinks to about (13.9, 14.2). NUMERICAL, with a safety factor 1.02. A verified upper solution of the control equation would make it a theorem.
- *Lower limit for s₊ of this type.* If the sharpness claim is correct, no criterion that uses only d and m₂−m₁ can have a leading coefficient below one half of that of (T). If the threshold of (T) could be halved at all widths, (T)/2 would first hold at s/s* = 1.10, 1.45, 1.73, 2.29, 1.21 on the initial cone. This is a guide, not a bound, because the claim is asymptotic. So such criteria on the initial cone should not reach s*, and evolution is necessary to go further.

3.8 **After evolution [NUMERICAL]** (`lin_cone.py`). On later cones, before the first trapped sphere, (T) holds at 1.05 to 1.75 s* for h = v and at 2.5 s* for the pulse. For h = v this occurs only in the last few cones before the trapped sphere, for two adjacent spheres. For the pulse at 1.05 to 1.75 s* the largest ratio is 0.77 to 0.96. So a short controlled evolution gains little: from 3.09 to about 2.5 for the pulse.

3.9 **Cicortas–Rodnianski, arXiv:2612.15843.** I read Theorem 1.1 and part of the outline. It treats 2+1 dimensions with Λ < 0. It gives data φ_λ, λ ∈ (−ε,ε), of class C³: no singularity for λ < 0, a locally naked singularity for λ = 0, trapped spheres for λ > 0. All statements are for small λ.
- The method starts from an explicit self-similar approximation at the center (Garfinkle), and a second region near the cone where Λ dominates. Trapping for λ > 0 comes from the proof of weak censorship in 2+1.
- It does not transfer directly. In 3+1 there is no second scale from Λ, and no explicit threshold solution is known. It is complementary: it describes a neighborhood of a threshold, and the theorem here excludes amplitudes far from it.

## 4. Profiles and the weak end

4.1 h = v on [0,1]. Pulse: v·e^{−((v−1.2)/0.35)²} on [0,3]. Pair: e^{−((v−1)/0.3)²} − 0.55e^{−((v−2.2)/0.5)²} on [0,4]. Packet: sin(6v)e^{−((v−1.5)/0.6)²} on [0,3]. Step: ½(1+tanh((v−1)/0.1)) on [0,2].

4.2 **Which end is weak?** In log amplitude, the distance to s* is 0.86, 0.93, 1.10, 0.55 below, and 1.13, 1.41, 1.43 (2.73 with the gap), 0.77 above. **The upper end is weaker on all four profiles.**
- *Lower end is limited by* absolute values of h′ (no cancellation) and by independent worst cases for r, λ, and θ. The true K at s₋ is about 0.05 to 0.2, and the majorant reaches 0.5 to 0.9 there.
- *Upper end is limited by* the use of only two spheres on the initial cone. The bound N ≤ 1 in the loss term is the main loss for wide annuli.
- *Trapped sphere against not regular:* the inner data must be proved regular. For the packet this raises s₊ from 4.16 to 17.7.

4.3 **How to improve.**
- Lower: keep the sign of h, that is, enclosures of h − (linear evolution) and not of abs(h′). Or prove the K₂ theorem of 2.5.
- Monotone range: bound the solution for complex amplitudes by a majorant, and use the positive fourth-order term (W4_PROOF.md). Not done.
- Upper: a verified solution of the control problem in 3.7. Then more than two spheres.

## 5. A computer-assisted proof in the middle range: feasibility only

5.1 *Statement.* For one profile: regular on [s₋, s*(1−ε)], trapped on [s*(1+ε), s₊].
5.2 *Trapped side:* enclose the solution up to one sphere with λ < 0. This is an open condition and needs no estimate at the center after that. *Regular side:* enclose the solution until a cone with r₁·sup abs(p) ≤ 2. Then Theorem 1 finishes. This is much easier than the evolution up to arrival. With 0.85 in place of 2 the last part is longer.
5.3 *Cost (estimate, not measured).* Amplitude boxes must have a width proportional to abs(s−s*). About 20 to 50 boxes per factor 10 and per side, so 100 to 300 boxes for ε = 10⁻³. Each box needs a verified scheme with Taylor coefficients in s. The computing time should be hours on one machine. The work is in the verified remainder at the center (r → 0).
5.4 It cannot reach s* itself. The excluded band keeps a width ε > 0.
5.5 *Best first target:* h = v at one amplitude, for example 1.5 s*. One enclosure proves that a trapped sphere forms, and 3.6 gives it for all larger s.

## 6. First step that does not close

| step | first failing line |
|---|---|
| Regular range up to s* | Γ(x) < 1 fails at R·sup abs(h′) = 2.09; the worst case is the linear profile |
| K₂ in place of the slope | E ≤ c·sup_vK₂ with a small explicit c (2.5) |
| Monotone blueshift on all of [0,s₋] | ORDER2.md (5.8): the sum of the negative terms exceeds 1 near slope 0.875 |
| Trapped sphere for all large s, general h | (T) with a proved regular inner ray: largest ratio 0.684 for h = v. A central singularity before the inner ray arrives is not excluded |
| Packet, s/s* in (11.2, 15.5) | (T) gives 0.995 |
| Use of the constant 1/4 | the terms √(c+1) and (log(1+1/ε))^{1/2} in Theorem 5 exceed the gain at every practical width |

## 7. Not checked

- 7.1 No second reader. Read first: 3.4, then the majorant bounds in 2.3, then the step with Γ in 2.2.
- 7.2 (T), (M), and (U) for the profiles: A and m on the cone come from the trapezoid rule (at least 3000 nodes) with margins 0.05 % to 0.2 %. There is no rigorous quadrature bound. J uses lower sums. Only Theorem 1 uses interval arithmetic. `cert.py` of ORDER2.md was not converted.
- 7.3 The table at 800 cells was checked at the rounded values in 2.3 (`t800.log`).
- 7.4 Local existence, and continuation of an untrapped strip with r bounded below, are used as standard facts.
- 7.5 The 1991 paper of Christodoulou was not opened. No new literature search was made. No novelty is claimed for (T), (M), or (U).

## 8. Files (`range/`, run inside after `. ./env.sh` with `$PY`)

prof.py (profiles), slope.py, gamma_iv.py (needs mpmath: `uv run --no-project --with mpmath python gamma_iv.py`), slope_test.py (2.2), major.py, major800.py, t800.py (2.3), cstar.py (2.5), upper.py, nonreg.py, antan.py (3.3), massratio.py, mtest.py (3.4), closed.py (3.5, table in 3.7, packet gap), ctrl.py, ctrl_upper.py (3.7), lin_cone.py (3.8), tests.py (checks; (T) reaches at most 0.47 on regular runs), check.py (bounds of h″). Logs have the names of the scripts.

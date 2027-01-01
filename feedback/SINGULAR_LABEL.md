# The singular label along a line of data: the instability criterion without bounded variation (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every untrapped collapse, some nearby smooth data leave a neighborhood of the limit set, or become enclosed. In the spherically symmetric Einstein-scalar model a reviewed criterion (WHY_GROWTH Theorem 1) gives it from a mass-response inequality for one perturbation, under one further hypothesis (b): along the line of data, the label V(p) of the singular ray is continuous and of bounded variation.

**Result: removes hypothesis (b), if the response is read from the central blueshift K_c in place of the mass M. Does not remove (b) from the criterion in its form with M.**
1. **Theorem 2 (PROVED HERE, input: a preprint extension theorem).** Take any C¹ line of smooth data. At each datum of an interval of singular data, let the response of K_c at a fixed ray be larger than the response to a shift of the singular ray, by more than a logarithm, and let K_c grow at most logarithmically. This is impossible. Nothing is assumed on V. No sign, no uniformity, no echoing, no cone field, and no compactness is assumed. The monotonicity of V is a conclusion on a subinterval.
2. **The threshold is the same as before:** growth rate above 1−κ.
3. **The response has one sign on all eleven stored echoing solutions (NUMERICAL).** Along the leading mode δK_c > 0 at all phases. So the hypothesis on the response is satisfied in the linear theory on each of them.
4. **Theorem 1 (PROVED HERE, same input).** If ∂_pK_c ≥ −C(1+K_c) near the singular rays, V is nonincreasing along the line.
5. **Theorem 3 (PROVED HERE).** With M, a growth rate λ of one sign forces V to be not better than Hölder continuous with exponent (1−κ)/λ. If V has bounded variation, continuity of V and hypothesis (c) are not needed.
6. "More mass inside the cone gives an earlier singular ray" is **REFUTED** (project results). "V is monotone on each side of a threshold" does **not** follow from the threshold structure alone; bounded variation does, for one growing mode.

**Implication:** the criterion now has one open part and not two: growth of one scalar response above the rate of the shift, at each untrapped datum. This growth is not proved for any unknown collapse, and "untrapped" does not yet enter. The logarithmic bound (2) below is a further condition; it is expected under smooth compactness and it is open in general.
**Verdict: good for the criterion, neutral for WCC and SCC (no case is proved).**

One author (AI), no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier), **[file]** (project statement, not checked again), **NUMERICAL** (double precision, no enclosure), **OUTLINE**, **HEURISTIC**, **OPEN**, **REFUTED**.
[WG] WHY_GROWTH, [RW] REVIEW_WHY_GROWTH, [D] DOMINATION, [GA] GROWTH_A, [NL] NOLIMIT, [RS] ROUND_SMOOTH, [OF] OUTFLOW, [OPr] ORDER_PROOF, [GM] GLOBAL_MONOTONE.

---

## 1. Setting

- Labels: u = v at the center, r = v/2 on the first cone u = 0. h_p, p ∈ J, is a C¹ curve of smooth data, J an interval. V(p) ∈ (0,∞] is the first singular label. a = μ/(1−μ), μ = 2m/r, ν = −∂_ur, λ_r = ∂_vr.
- **Central blueshift.** K(u,v) = ∫₀^u aν/r du′ on the ray v, and K_c(c) = K(c,c) for c < V. So ∂_vr = ½e^{−K} on every cone, and K ≥ 0.
- On the center the proper time satisfies dτ = 2∂_vr dc = e^{−K_c}dc. *In words:* K_c is the logarithm of the rate at which labels arrive at the central observer.
- Ω = {(p,c) : p ∈ J, 0 ≤ c < V(p)}. Write K(p,c) for K_c of h_p. Continuous dependence on regular triangles gives: V is lower semicontinuous ([RS] Lemma 1, [file]), Ω is open in J×[0,∞), and K, ∂_pK are continuous on Ω.
- On v < V before the singular point there is no sphere with μ ≥ 1, also if the exterior is trapped ([file] LIMITS 2.4: after such a sphere the ray cannot reach a regular center).

**(X) [CITED: arXiv:2610.20469v1, Theorem B; statement read, proof not checked].** For C¹ characteristic data with ∂_vr = ½ and μ < 1 on the first cone, a development that is regular on all smaller triangles and has sup K < ∞ on the triangle 0 ≤ u ≤ v < V extends as a regular C¹ solution beyond V.
- *Comparison with the use.* The function γ₀ of that theorem is K(u,v). K increases in u on each ray, so its supremum over the triangle is sup_{c<V}K_c(c). Smooth data stay smooth on a regular C¹ triangle [standard]. So at each first singular label
> (1.1) limsup_{c→V(p)}K(p,c) = ∞.

---

## 2. Monotone singular label

> **Theorem 1 [PROVED HERE; input (X)].** *Let c₀ < V(p) for all p ∈ J, and let*
> (1) ∂_pK(p,c) ≥ −C(1+K(p,c)) *for p ∈ J, c₀ ≤ c < V(p).*
> *Then V is nonincreasing on J, with values in (c₀,∞]. So if V(p) < ∞, all p′ > p in J are singular.*
>
> *Proof.* (1) says that (1+K(p,c))e^{Cp} does not decrease in p, as long as c < V. Suppose p < p′ and V(p) < V(p′). V is lower semicontinuous, so it has a minimum c_m on [p,p′], attained at some p̂. Then c_m ≤ V(p) < V(p′), so p̂ < p′. For c₀ ≤ c < c_m all points (q,c), q ∈ [p̂,p′], lie in Ω. So 1+K(p̂,c) ≤ e^{C(p′−p̂)}(1+K(p′,c)). The right side is bounded for c ≤ c_m, because c_m < V(p′). The left side is unbounded by (1.1). Contradiction. ∎

- *V = ∞ is permitted, and so are trapped exteriors.* No continuity of V is used.
- *Sharper form.* −C(1+K) can be replaced by −g(K) with ∫^∞ds/g(s) = ∞. The pure shift with V′ > 0 has ∂_pK = −const·e^{K/β}, β = κ/(1−κ). It violates every such bound, as it must.
- *With C = 0* also the central singular time u_\* = ∫₀^Ve^{−K_c}dc does not increase.
- *Overlap.* SHARP2 Lemma 1 and [OF] Lemma 1 are this statement for amplitude lines with an ordering hypothesis. New here: any line, a one-sided bound in place of an order, and V = ∞.
- *Without the preprint:* assume (1) for K(u,c) at all u ≤ c. On the singular ray K(u,V) → ∞ by [GA] Theorem 2, and the same proof applies (this is the proof of [OF] Lemma 1).

---

## 3. The criterion without hypothesis (b)

Conditions at one datum p with V(p) < ∞, with constants that may depend on p:
> (2) K(p,c) ≤ C_p(1+log 1/(V(p)−c)) *for c near V(p);*
> (3) (V(p)−c)|∂_pK(p,c)| / log(1/(V(p)−c)) → ∞ *as c → V(p).*

> **Theorem 2 [PROVED HERE; input (X)].** *Let h_p, p ∈ J, be a C¹ curve of smooth data with V(p) < ∞ for every p ∈ J. Then (2) and (3) cannot both hold at every p ∈ J. The set of p at which one of them fails is dense in J.*

*Proof.* It is sufficient to treat J itself, since subintervals satisfy the same hypothesis. Suppose that (2) and (3) hold at every p.
1. *Sign at each datum.* By (3) ∂_pK(p,·) has no zero on some interval (V(p)−1/n,V(p)). By continuity it has one sign there. So J = ∪_n(A_n⁺ ∪ A_n⁻), A_n^± = {p : ±∂_pK(p,c) ≥ 0 for V(p)−1/n < c < V(p), c ≥ 0}.
2. *One sign on an interval.* By Baire's theorem one of these sets, A, is dense in some interval J₁. Reverse p if necessary, so that the sign is +. V is finite and lower semicontinuous, so it has a point of continuity p_\* inside J₁. Put V_\* = V(p_\*) and let J₂ ∋ p_\* be an open interval with |V−V_\*| < 1/(4n) on J₂. n can be increased first, so that c₀ := V_\*−1/(2n) > 0.
 Let p ∈ J₂ and c₀ ≤ c < V(p). Choose p_j ∈ A, p_j → p. Lower semicontinuity gives V(p_j) > c for large j. Also c ≥ V_\*−1/(2n) > V(p_j)−1/n. So ∂_pK(p_j,c) ≥ 0, and in the limit ∂_pK(p,c) ≥ 0. **This is (1) on J₂ with C = 0.**
3. By Theorem 1 V is nonincreasing on J₂. So it has a finite derivative at almost every p ∈ J₂ (Lebesgue).
4. *A good point.* Let E_n be the set of p ∈ J₂ with K(p,c) ≤ n·log(1/(V(p)−c)) for V(p)−c < 1/n. Let F_{N,n} be the set with (V(p)−c)∂_pK(p,c) ≥ N·log(1/(V(p)−c)) for V(p)−c < 1/n. These sets are Borel, since rational c suffice. ∪_nE_n = J₂, and ∪_nF_{N,n} = J₂ for each N. So at almost every p₀ the derivative V′(p₀) is finite, p₀ is a density point of one E_n, and for each N a density point of some F_{N,n(N)}. Fix such a p₀ and L > max(1,|V′(p₀)|). Fix N > 40Ln.
5. *One fixed ray.* For small ρ > 0 let c = V(p₀)−2Lρ. For p ∈ [p₀,p₀+ρ]: Lρ ≤ V(p)−c ≤ 2Lρ. Choose p₁ ∈ E_n ∩ [p₀+ρ/2,p₀+ρ]. Then, since K ≥ 0,
 ∫_{p₀}^{p₁}∂_pK(p,c)dp = K(p₁,c)−K(p₀,c) ≤ n·log(1/(Lρ)).
 The integrand is nonnegative. On a part of [p₀,p₁] of length at least ρ/4 it is at least N·log(1/(2Lρ))/(2Lρ). So the integral is at least N·log(1/(2Lρ))/(8L). For ρ → 0 this gives N ≤ 8Ln. Contradiction. ∎

**What the proof does and does not use.**
- The ray c is *fixed* over the interval [p₀,p₀+ρ]. So no term ∂_cK·V′ occurs, and the chain rule is not needed. This is the place where (b) entered before.
- Bounded variation is a conclusion. It follows because K_c is a scalar that (i) is unbounded at c = V and bounded at c < V, and (ii) has a response of one sign. The mass has property (i) only in the limit r → 0 on inner rays, and its sign fails there ([OF] Proposition 5).
- **[OF] Proposition 5 does not affect this argument.** M ≥ 0 on inner rays is not used. In terms of M the response is
> (3.1) ∂_pK(p,c) = ∫₀^{c/2} 2M_c(r)/((1−μ)²r²) dr,
 an integral over the whole ray. *Proof.* The ray c starts at r = c/2 for each p, K_c = ∫₀^{c/2}a dr/r, and δa = 2M/(r(1−μ)²). ∎ The negative parts near a zero of the central gradient have size r³ in M, and they can be outweighed. Section 5 shows that they are, on the leading modes.

> **Theorem 2′ [PROVED HERE; input (X)].** *Let (1) hold on J. Then the set of p ∈ J with V(p) < ∞ at which (2) holds and (3) holds with ∂_pK in place of |∂_pK| has measure zero.*
> *Proof.* By Theorem 1 {V < ∞} is an interval that contains each later p, and V is monotone on it. Let S be the set in question. Apply steps 4 and 5 at density points, with E_n, F_{N,n} ⊂ S. Outside F_{N,n} the integrand can be negative, so use ∂_p[(1+K)e^{C(p−p₀)}] = e^{C(p−p₀)}(∂_pK+C(1+K)) ≥ 0, which is at least ∂_pK where ∂_pK ≥ 0. The left side becomes at most 2(1+n·log(1/(Lρ))) for small ρ. ∎

Theorem 2′ permits regular and trapped data on the line. It is a statement on measure, not only on intervals.

**Consequence for M4′ [PROVED HERE from [RS] 2.6].** If each nonempty open subset of each P_R contained a C¹ segment of data with (2) and (3) at every point, then int P_R = ∅ for each R, which is M4′ in this model. V need not be continuous on the segment.

**The threshold.** Near an echoing solution V−c ~ r_C^{1−κ} up to a periodic factor, and K_c = (κ/(1−κ))·log(1/(V−c))+O(1). A mode of rate λ per unit of −log r_C gives ∂_pK ~ (V−c)^{−λ/(1−κ)}. So (3) holds if λ > 1−κ and the periodic factor has no zero. For the pure shift (V−c)∂_pK is bounded, so (3) fails by the logarithm only.

**Status of (2).**
- It holds for self-similar and echoing interiors.
- [OUTLINE] It holds if the rescaled states are precompact in C¹ with regular centers and the gap 1−κ is uniform: the ray c leaves a neighborhood of C after a time O(log 1/(V−c)), and it reaches the center a bounded time later.
- On amplitude lines under (E_c) it holds for almost every amplitude with C_p = 1 in front of the logarithm ([NL] 2.5, [file]).
- In general it is OPEN. It cannot be omitted in this proof: K = 1/(V(p)−c) with V′ < 0 satisfies the other hypotheses.

---

## 4. Amplitude lines: relation to T1

T1 says that K does not decrease with the amplitude at fixed labels. It is open ([OPr] 1.1). I read its statement and Theorems 1, 2 there. I did not prove it.
- **Theorem 2 does not need T1.** It needs (2) and (3) for the amplitude response, and then the order on a subinterval of singular amplitudes is a conclusion.
- T1 at the labels (c,c) gives (1) with C = 0, so Theorem 2′ applies. (1) is weaker than T1: it is needed only for c near V, and it permits a loss.
> **Corollary [PROVED HERE, conditional on (E_c); inputs (X), [NL] 2.5].** *On a line s·h, if (1−e^{−K_c})/s² does not decrease at fixed label, then (3) fails at almost every singular amplitude.*
> *Proof.* (E_c) and K_c ≥ 0 give (1) with C = 0. (2) holds almost everywhere. Use Theorem 2′. ∎
- *Earlier result.* SHARP Theorem 2 excludes the naked amplitudes with (V−y)κ unbounded, under (E) and concavity. There any unbounded sequence is sufficient and there is no logarithm, but the hypotheses are stronger and concern amplitude lines only.

---

## 5. The sign of the blueshift response on the stored solutions [NUMERICAL]

`singular_label/clock.py`, log `clock.log`. Leading mode, label of C fixed, normalized to sup norm 1 and to M > 0 on C. The ray that reaches the center at time t is traced back to the region next to C. δK_c at fixed label is the integral of the linearized integrand along this ray, including the displacement of the ray.

| solution (data set) | κ | λ | λ/(1−κ), needed > 1 | min δK_c | max δK_c | share of phases where K_c of the background decreases |
|---|---|---|---|---|---|---|
| 1 (48×64) | 0.386 | 2.674 | 4.36 | 3.3·10⁻² | 0.101 | 0.38 |
| 2 (B) | 0.661 | 2.877 | 8.49 | 3.1·10⁻³ | 0.051 | 0.24 |
| 3 (B) | 0.768 | 3.092 | 13.3 | 7.6·10⁻⁴ | 0.057 | 0.15 |
| 4 (C) | 0.825 | 3.213 | 18.3 | 1.2·10⁻⁴ | 0.031 | 0.10 |
| 5 (B) | 0.859 | 3.289 | 23.3 | 2.2·10⁻⁵ | 0.022 | 0.07 |
| (2,1) (B) | 0.550 | 2.564 | 5.69 | 6.3·10⁻³ | 0.042 | 0.30 |
| (3,1) (B) | 0.682 | 2.451 | 7.70 | 1.7·10⁻² | 0.174 | 0.23 |
| (4,1) (B) | 0.758 | 2.372 | 9.79 | 8.2·10⁻³ | 0.106 | 0.17 |
| (3,2) (B) | 0.730 | 2.558 | 9.49 | 8.3·10⁻⁴ | 0.031 | 0.13 |
| (5,1) (B) | 0.806 | 2.315 | 11.9 | 4.4·10⁻³ | 0.069 | 0.16 |
| (6,1) (B) | 0.838 | 2.274 | 14.0 | 3.1·10⁻³ | 0.055 | 0.14 |
| K = 1/3, shift with V′ < 0 (closed form) | 1/3 | 2/3 | **1** | one sign | – | 0 |

- **δK_c has one sign at all phases on all eleven solutions, and it has the sign of M on C.** K = 1/3 fails (3), as it must: an open set of data converges to it.
- *Accuracy.* Second grids for all except solutions 4 and 5: the minima agree to 1 % for all except (6,1), where they differ by 5 % and the period differs by 1.6 %.
- *Control.* The mode "same solution, neighboring ray called C" has an exact δK_c. In integrated form it is reproduced with an error of at most 5·10⁻⁴ for solution 1 and 10⁻⁴ for the others, relative to the range of K_c.
- *Decreasing minimum.* For zero drift it falls from 3·10⁻² to 2·10⁻⁵. Only positivity for each solution is needed. No uniform statement is supported.
- *A consequence.* K_c of the background is not monotone in time on any of the eleven. So a shift of V gives δK_c of both signs. A response of one sign that does not decay relative to the shift is therefore not a shift. This is the mechanism of SHARP2 Theorem 1 and R1_CERT Proposition 6.
- *Limit.* This is the linear response of one mode on one orbit. (3) at a datum needs also a nonzero component of the perturbation along this mode. Nothing is tested on an unknown solution.

---

## 6. What remains true with the mass M

> **Theorem 3 [PROVED HERE].** *Let p₀ ∈ J, V(p₀) < ∞, α ∈ (0,1], and V(p) ≥ V(p₀)−L(p−p₀)^α for p₀ ≤ p ≤ p₀+ρ₀. Put c = V(p₀)−2Lρ^α, ρ ≤ ρ₀. Then for every radius r on the ray c*
> (6.1) |∫_{p₀}^{p₀+ρ}M_p(c,r)dp| ≤ r/2, *M_p(c,r) = ∂_pm(h_p,c,r).*
> *Proof.* c < V(p) on this interval, so m(h_p,c,r) is C¹ in p, and 0 ≤ 2m/r < 1 there (Section 1). ∎

- **V of bounded variation, no continuity.** V is differentiable at almost every p₀. Take α = 1. Then the mean of M over [p₀,p₀+ρ] is at most L·r/(V(p₀)−c). At the radius where the ray c leaves the neighborhood of C this is of size e^{−γ}. So the conclusion of [WG] Theorem 1 holds with the same threshold, without continuity of V, without hypothesis (c), and without Baire's theorem. The mass must be read on rays just inside C, and its sign must hold there for p near p₀.
- **Jumps.** They need no separate treatment. A jump of V is not by itself M4′: V is continuous on a residual subset of int P_R, and M4′ is asked for generic data and for states rescaled to their own singular ray.
- **Necessary roughness.** Let also V(p) ≤ V(p₀)+L(p−p₀)^α. If M has one sign and size r·e^{λt} on these rays, with one constant for p near p₀, (6.1) gives λ ≤ (1−κ)/α near an echoing solution. So V is not Hölder continuous at p₀ with an exponent above (1−κ)/λ. This agrees with the scaling of [RW] and with its example 4.2.
- **Does M ≥ 0 near C give monotone V? No [PROVED as a limit of the method].** The abstract family of [RW] 4.2 has M ≥ 3/4 near the curve c = V(p), and V is not of bounded variation. The sign must be known down to the center, in the integrated form (3.1).

---

## 7. The three ways around (b) in the task

**(i) Choice of the line.**
- *Perturbations supported in v ≥ V(h₀).* The solution on v < V does not change, so V is constant and (b) holds trivially. But then M = 0 and ∂_pK = 0. PROVED HERE; this is Christodoulou's class.
- *Perturbations supported strictly inside, v ≤ v₁ < V.* The statement "the exterior is unchanged up to the cone" is **false**. Only the field on the first cone is unchanged for v > v₁. The mass m(0,v) changes for v > v₁, and the solution at (u,v) depends on all data in [0,v]. The singular point has v₁ < V in its past. So a domain-of-dependence argument gives no information on V. PROVED HERE.
- *Relabeling.* h_p(s·) has the singular label V(p)/s. With s(p) = V(p)/V(0) the label is constant. But the curve p ↦ h_p(s(p)·) is only as regular as V, and its tangent contains s′(p). The term returns. So gauge freedom gives nothing. PROVED HERE.

**(ii) Order by mass. REFUTED as a general principle.** [GM] 4.3 [file, PROVED there for weak fields]: data that are larger in φ_v, in θ², and in m(r) on the first cone can have a smaller K at the last ray. [GM] 4.4 [file, NUMERICAL]: such data disperse, while the smaller data trap. So "more mass" does not order the singular rays. What orders them is K_c itself (Theorem 1).

**(iii) Central time in place of the label.** This also works, with the larger threshold 1.
> **Proposition 4 [PROVED HERE; input [GA] Theorem 2].** *There is a universal q₀ > 0 with this property. Let q < q₀, u = central proper time, A(p,u,r) = ∫₀^r a dr′/r′ on the cone u, and R(p,u) the radius with A(p,u,R) = q. If R does not increase in p at fixed u, for u₀ ≤ u < u_\*(p), then u_\* is nonincreasing in p. No cone field, no compactness, and no continuity of u_\* is needed.*
> *Proof.* Use the proof of Theorem 1 with K replaced by −log R and V by u_\*, which is lower semicontinuous. On regular cones R is positive and continuous. One needs liminf_{u→u_\*}R = 0 at a singular point. If R ≥ ρ₀ on all late cones, then for r ≤ ρ₀/e, since m does not decrease in r, μ(r) ≤ e∫_r^{er}μdr′/r′ ≤ eq. So a_C ≤ eq/(1−eq) at late times, and limsup γ/t ≤ eq/(1−eq). For small q this is below the universal m₀ of [GA] Theorem 2. Contradiction. ∎
- So step 5 of [D] holds without its cone field, if the sign of the response of R is assumed. With |log R| ≤ C_p·log(1/(u_\*−u)) and (u_\*−u)|∂_plog R|/log(1/(u_\*−u)) → ∞, the proof of Theorem 2 applies without change. The needed growth rate is then above 1 and not above 1−κ.
- The sign holds on the leading modes of all eleven solutions for q = 0.1 ([D] Section 4, NUMERICAL; confirmed for six of them in REVIEW_DOMINATION). The level q = 0.1 is **not** covered by this proof: there eq/(1−eq) = 0.37, and m₀ ≤ 1/3 ([GA] 4.2). For limit sets with compactness, as in [D], R → 0 holds for every level used there. Levels down to about 0.02 also pass in [D] (`order.log`); q₀ is not explicit. Regularity of R in p is as in [D] 3.2.
- *The mass at central time* has the same property as in Theorem 3, but its sign on C fails for solution 1 and (3,2) ([D] Section 4). So R is the better quantity.

---

## 8. The threshold and the Hölder scaling

Let p = 0 be a collapse with limit an echoing solution with exactly one physical growing mode, real, of rate λ > 1−κ. Put λ′ = λ/(1−κ).
1. *Scaling [HEURISTIC in general].* On a side on which the branch of the unstable set collapses, V(0)−V(p) = |p|^{1/λ′}(P(log|p|)+o(1)), P periodic. Solution 1: 1/λ′ = 0.229. [NL] 2.4 measured 0.23.
2. **Bounded variation [PROVED HERE if the formula holds also for the first derivative, with P ∈ C¹].** Then |V′| ≤ C|p|^{1/λ′−1}, which is integrable. So V has bounded variation on this side up to p = 0, although it is not Lipschitz continuous. Bounded variation does not need monotonicity here.
3. **Monotonicity does not follow from the threshold structure. REFUTED as a deduction.** V(0)−V(p) = p^{1/λ′}(1+½sin(n·log p)) with n > 2/λ′ has the same scaling, the same singular and regular sides, and it is not monotone near 0. This is an abstract function and not a solution.
4. Monotonicity follows from (1). By Section 5 the linear part has the correct sign on all eleven solutions. The nonlinear part, on perturbations of order one, is not covered [OPEN].
5. *The other side.* If it disperses, V = ∞ there. V then jumps at p = 0, and it has no bounded variation across 0 as a real function. Theorem 1 permits this case.
6. **Stable collapse, K = 1/3.** The only response that does not decay faster is the shift, so V is expected to be C¹ in p [OUTLINE, from [GA] Theorem 5; confirmed in closed form on the family of curved homogeneous universes in [RW] 5]. K_c = ½log(1/(V−c))+O(1), so ∂_pK = −½V′/(V−c) to leading order. (1) holds if V′ < 0. (3) fails. At a zero of V′ the sign of ∂_pK changes, so (1) is sufficient and not necessary for bounded variation.

**No contradiction with the model in [RW] 4.3.** There V is nowhere differentiable for rates above 1−κ. By Theorem 2 such a model cannot have a scalar K_c with (1.1), (2), and (3) at each p. On a closed curve of data the reason is simple: K(·,c) is one function on the curve, so its derivative cannot be positive everywhere.

---

## 9. Controls

| control | (1) near V | (2) | (3) | Theorem 2 says | correct? |
|---|---|---|---|---|---|
| K = 1/3, open set of collapses | yes if V′ < 0 | yes | **no** | nothing | yes |
| eleven echoing solutions, leading mode | yes (linear, NUMERICAL) | yes | yes | no interval of such data | agrees with EXIT_ECHO Theorem 5 |
| abstract example SHARP 3.6: K_c = −log(1−s²y²), V = 1/s, each s naked | yes | yes | **no**: (V−y)∂_sK is bounded | nothing | yes |
| abstract example [NL] 4.6, entropy equal to growth | yes | yes | **no**: ∂K ~ 1/(V−y) | nothing | yes |
| K = 1/(V(p)−c) | yes | **no** | yes | nothing | yes |
| Christodoulou's exterior perturbations | yes, ∂_pK = 0 | – | **no** | nothing; his instability comes from the exterior | yes |
| closed curve of data (solenoid, torus) | not with a strict sign | – | not at each point | no contradiction | yes |

---

## 10. Strongest statement, and what is open

> **Statement.** *In the spherically symmetric Einstein-scalar model, no C¹ curve of smooth data consists of collapses at each of which the central blueshift grows at most logarithmically in V−c and responds to the curve by more than log(1/(V−c))/(V−c).*

| part of the former criterion | now |
|---|---|
| (b) V continuous and of bounded variation | **not assumed**; a conclusion on a subinterval |
| (c) uniform decay of the shift term | not needed |
| M on C has one sign and r^{−s}M has a positive lower limit | replaced by (3) for K_c. One sign is a conclusion at each datum |
| – | (2), new, OPEN in general, true for echoing limits |

- **(3) is the whole open step [OPEN].** I have no argument for it from the field equation. For K = 1/3 it fails exactly at the border, so "untrapped" must enter in its proof.
- *(3) is not weaker than the condition on M, by a known argument.* (3) needs the sign of an integral over the whole ray, including the center. The condition on M needs the sign on C only. For one echoing orbit both give a mode with rate above 1−κ.
- *Logical caution.* Stated for all open subsets of P_R, "(2) and (3) hold" is equivalent to int P_R = ∅, like (MR) in [RW] 6. Its use is that (3) can be tested at a single solution.
- *Vacuum [HEURISTIC].* K_c has a meaning without symmetry: the logarithm of the redshift from the data to a central observer. The proof of Theorem 2 needs one scalar K(p,c) with an unbounded limit at the tip, and a tip described by one parameter. In vacuum the tip has four coordinates, and no theorem of type (X) is known to me.

**Next steps.** (1) A second reader for Theorem 2, step 2. (2) The recursion of [OF] Theorem 2 with K_c in place of q. (3) A proof of (2), or a proof that its failure is exceptional on general lines.

---

## 11. Weak points

1. No second reader. Check first: Theorem 2, step 2 (the set A is only dense, and lower semicontinuity is used twice), and step 5 (the density of E_n and F_{N,n} on the right side of p₀).
2. **(X) is a preprint, version 1.** I read its Theorem B through a page extraction of the first half of the text. I did not check its proof. Theorems 1, 2, and 2′ depend on it. Theorem 3 does not. Proposition 4 uses [GA] Theorem 2 in its place.
3. K must be C¹ in p up to the center on regular triangles. This is standard continuous dependence and is not written here.
4. (2) is a true additional hypothesis. WHY_GROWTH Theorem 1 does not have it.
5. (3) needs a lower bound at *all* late labels c. A response with zeros at some phases violates it, and then Theorem 2 says nothing. Theorem 2′ has the same limit.
6. Table of Section 5: one leading mode for each solution, stored backgrounds in double precision, one grid for solutions 4 and 5. For solution 5 the minimum is 10⁻³ of the maximum. Its sign rests on method 2 of the script only.
7. Method 1 of the script uses time derivatives. It has spikes: its largest difference from method 2 exceeds the minimum of δK_c on several solutions, and it alone would give a wrong sign at some phases. I first saw these negative values. Method 2 has no time derivative and agrees with the exact control. The first form of the control also used a derivative and failed on the sets for (5,1); it was replaced by the integrated form.
8. The relation between the linear table and (3) at a datum that converges to an echoing solution is the usual spectral expansion. It is not written here.
9. *Overlap.* The Lebesgue step and the fixed-label comparison are in SHARP 3.3, [NL] 2.5, and [D] step 7. The Baire step is similar to [WG] Proposition 2 and [RW] Section 3. New, as far as I found in the project: the combination without any hypothesis on V, and the table of Section 5.
10. No literature search was made, except that arXiv:2610.20469 was opened. No claim of novelty. No copy of a paper is stored.

**Files** (`singular_label/`; run inside with `../.venv/bin/python -B clock.py <names>`): `clock.py`, `clock.log`. The run over 20 data sets takes about one minute. It reads `domination/data/` only. No existing file was changed. No git command was run.

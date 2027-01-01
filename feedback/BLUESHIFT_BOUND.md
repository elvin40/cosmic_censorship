# The blueshift on the past cone against the regularity of the data (2027-01-01)

**Link to WCC/SCC.** Weak cosmic censorship in the spherically symmetric Einstein-scalar model is proved for BV data (Christodoulou) and open for smooth data. The campaign has a claimed theorem for fields in the C^{1,β} closure of smooth data with small β, and a reduction: for every β > 0, density of good data in that class is equivalent to one lower bound (K_β) on the blueshift along the past cone of an untrapped collapse. A proof of (K_β) for larger β pushes the regularity of the censorship theorem upward, toward smooth data. A bound e ≥ k for all k would give smooth data.

**Result.** (K_β) is **not proved** for any new β, and smooth censorship stays open. The proposed codimension argument on the past cone is **refuted**. What is proved:
1. **Theorem 1 (regularity against blueshift) [PROVED HERE, given project inputs].** Let the data have order s at the singular ray (f = rφ_v ∈ C^s), 0 < s < 1, and mean blueshift κ₀ = liminf γ/t with e₀ = κ₀/(1−κ₀) < s. Then the collapse has rescaled limits, recurrent in the sense of an ergodic measure with mean blueshift ≤ κ₀, that are **C^∞ near the past cone**. So low blueshift is possible in only two ways: the data are rough of order at most e₀, or the limits are smooth.
2. **Theorem 2 (self-similar class, sharp) [PROVED HERE, given reviewed project files].** An untrapped self-similar solution with f ∈ C^s across the past cone has e ≥ s. The conjecture "E(s) ≥ s" is true in this class. Christodoulou's solutions have equality.
3. **Theorem 3 (reduction for each finite order) [PROVED HERE, given inputs].** If generic completeness of null infinity fails in the closure of smooth data in C^s (any s > 0), then there is a nonflat eternal limit of smooth data, smooth near its past cone, with untrapped exterior, and with **0 < e ≤ s**. So the problem for f ∈ C^k sees only blueshift exponents in (0,k]. Every echoing solution with e > k is harmless for it.
4. **The codimension argument is REFUTED.** For smooth data, "the first ⌈e⌉ transversal channels have zero coefficient" holds at *every* datum whose cone jets stay bounded. It is an identity and not a condition. K = 1/3 satisfies it on an open set of smooth data. In data with a break at the cone the same channels do give exactly ⌈e⌉ conditions.
5. **No positive universal lower bound that is explicit** is proved for κ. An explicit bound is proved for another quantity: each nonflat eternal solution with bounded r∂_rh has sup 2m/r ≥ 0.153 in the past of the tip (Proposition 5).

**Implication:** the exact lower bound of e over all untrapped collapses with data of order s < 1 is governed by min(s, e_smooth), where e_smooth is the infimum over limits that are smooth at the cone. Solution 1, if it has the computed value, gives e_smooth ≤ 0.629. So no bound E(k) ≥ k is possible for k ≥ 1, and the blueshift alone cannot give smooth censorship. For φ ∈ C² (k = 1) the only known untrapped solution that must be treated is solution 1.
**Verdict: good for the finite-order reduction (infinitely many long-period solutions drop out at each order), neutral for WCC (no new β), bad for the codimension argument on the cone.**

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed; project inputs named), **CITED** (text opened, identifier), **[file]** (project statement, not derived again), **NUMERICAL**, **OUTLINE**, **HEURISTIC**, **OPEN**, **REFUTED**. Script: `blueshift_bound/check.py`, log `check.log`.
[SW] SCALAR_WCC, [GA] GROWTH_A, [RGA] REVIEW_GROWTH_A, [GB] GROWTH_B, [TR] TRANSFER_2P1, [Lim] LIMITS, [Dr] DRIFT, [NL] NOLIMIT, [ND] NODUST, [RS] ROUND_SMOOTH, [EE] EXIT_ECHO, [SS] SS_EXTERIOR, [C] COUNTING, [SN] SMOOTHNOISE, [IF] INDEX_FORMULA, [OP] OPEN_PROBLEM, [WG] WHY_GROWTH, [ES] EXIT_SMALL.

---

## 0. Setting and the laws on the cone

O = first singular point, V its label, C its past cone, t = −log r_C, σ = log(r/r_C), a = μ/(1−μ), θ = r∂_rφ, ζ = −r∂_uφ/ν, W = exp∫_σ^0(1−a). P = data that are untrapped before O, P_R = those with V ≤ R. D is the derivative along ingoing rays in the time t; on a ray σ′ = 1−W.
> (0.1) Dθ = W(aθ+ζ), W_σ = W(a−1), a_σ = (1+a)(θ²−a), ζ_σ = −aζ−θ.
> (0.2) On C: θ′ = aθ+ζ, a′ = (1+a)(a−ζ²).

γ = ∫a_C dt, **b = t−γ**. Then ∂_vr = const·e^{−γ} on C, and a label interval of width h next to C has relative width h·e^{b}.

*Correction of the law in the task.* "dμ/dt = μ−(1−μ)ζ²" is right: a′ = (1+a)²μ′ gives (0.2).

**Universal bounds at every first singular point**, no smoothness needed ([NL] 3.1, 3.3): 0 ≤ a ≤ A for v ≤ V; ∫_Iθ²dσ ≤ Cℓlog(1/ℓ) on intervals of length ℓ; |ζ| ≤ C(1+|ζ_C|) near C; ∫_t^{t+1}ζ_C² ≤ C. The set 𝒳 of rescaled orbits and limits is compact, and a_C is a continuous function on it ([RS] 2.3).

**Lag.** For c ∈ (0,1): D_c(t) = sup_{t′≤t}[c(t−t′)−(b(t)−b(t′))]. With τ = t−t′, Δb = b(t)−b(t′):
> (0.3) D_c(t′) ≤ D_c(t)+Δb−cτ.

---

## 1. Task 1: (K_β), and "C^k-small if and only if k < e"

> **(K_β)** ([SW] 3.3). *Each nonempty set of smooth data that is open in the topology of 𝒴_β (closure of smooth data in C^{0,β} for f) and is contained in one P_R contains a datum for which, for some n > β,*
> sup_t[γ(t)−nM(t)−(4n+½)log(2+t)] = ∞, M = max_{s≤t}b.
> *Sufficient: a datum with liminf γ/t > β/(1+β).*

(K_β) asks for **one** datum in each open set, not for all data.

**Derivation of the border [PROVED HERE, elementary].** Change f by pη((v−V)/h). At time t on C the change of θ has size pe^{γ(t)}, as long as its relative width σ = he^{b(t)} is at most 1. To reach order one before its width reaches one, it needs p ≥ e^{−γ(t)} at a time with he^{b(t)} ≤ 1. The smallest p is e^{−γ} with h = e^{−b}. Its C^k norm is ph^{−k} = e^{kb−γ}. For γ ~ κt, b ~ (1−κ)t this is h^{e−k}, e = κ/(1−κ). So it tends to 0 if and only if k < e. ∎
- That such a change really traps is [TR] Theorem A. That a change of order n with sup(γ−nb) < ∞ does not trap near C is [TR] Theorem B. So the border is exact near C.
- In general e must be read as γ against the running maximum M of b, because the width must stay small at all earlier times.

**A direction error in the task.** The task expects transversal derivatives of order j to *grow* like r^{−(je−…)}. In the scale-invariant variable σ the opposite holds. By [Lim] (3.1), ∂_σ^jθ on C has the homogeneous rate
> (1.1) (j+1)a−j, so its factor is e^{γ−jb}.

It grows for j < e and decays for j > e. Each further transversal derivative is **damped** by e^{−b}. So there are ⌈e⌉ amplified channels, j = 0, …, ⌈e⌉−1. For solution 1 there is one, j = 0.

---

## 2. Regularity against blueshift

### 2.1 A collar estimate with the sharp order
[Dr] Theorem 1 needs m derivatives with mc ≥ A+3. The following needs only the sharp order.

> **Lemma 1 [PROVED HERE; inputs: universal bounds].** *Let 0 < s < 1, f ∈ C^s near V, 1/(1+s) < c < 1. There are d, B > 0, universal for given s, c, and a time t₂(data), such that for t ≥ t₂, with ρ(t) = d·e^{−D_c(t)},*
> (2.1) ρ^{1+s}[θ(t,·)]_{C^s([−ρ,0])} ≤ B.

*Proof.* Put ν = (1+s)c−1 > 0.
1. *Region.* By (0.1), on a ray near C, d log|σ|/dt = 1−a_C+O(|σ|log(1/|σ|)). If |σ(t)| ≤ ρ(t), then backward |σ(t′)| ≤ C|σ(t)|e^{−Δb} ≤ Cρ(t′)e^{−cτ}, by (0.3). |σ| is exponentially small backward, so the integral of the error is bounded, and it is small for small d. The regions |σ| ≤ ρ(t) are closed under backward rays.
2. *Two rays.* Let σ₁ < σ₂ ≤ 0 and ℓ = σ₂−σ₁. Since ℓ′ = ∫W(1−a)dσ, also ℓ(t′) = ℓ(t)e^{−Δb} up to a bounded factor. For δ = θ(σ₂)−θ(σ₁): δ′ = W₂a₂δ+S, and
 |S| ≤ C(1+|ζ_C|)(1+sup|θ|)ℓlog(1/ℓ),
 because (Wa)_σ and (Wζ)_σ contain θ² and θ only.
3. *Sup bound.* Let 𝓜(t) be the seminorm in (2.1). From ∫_Iθ² ≤ Cℓ′log(1/ℓ′) on an interval of length ℓ′ = min(ρ,𝓜^{−1/s}): sup|θ| ≤ C(log(1/ρ)+log(2+𝓜))^{1/2}.
4. *Homogeneous part.* The factor of δ/ℓ^s from t′ to t is Ce^{Δγ−sΔb}, and Δγ = τ−Δb. With the weight ρ^{1+s} and (0.3) the exponent is at most
 (1+s)(Δb−cτ)+τ−Δb−sΔb = **−ντ**.
5. *Source.* ℓ(t′) = ℓ(t′)^s·ℓ(t′)^{1−s}, and ℓ(t′) ≤ ρ(t′). So the source at t′ contributes at most Ce^{−ντ}(1+|ζ_C|)ρ^{2−ε}(log(1/ρ)+log(2+Z))^{1/2} to Z = ρ^{1+s}𝓜. This is sublinear in Z, and ζ_C is square integrable on unit windows.
6. So Z(t) ≤ Ce^{−ν(t−t₀)}Z(t₀)+B/2+½sup Z, as in [Lim] 3.3.4. ∎

- Step 4 was tested on 400 random histories (`check.py` 1; no violation).
- For integer orders m with (m+1)c > 1 the same weight ρ^{m+1} works in the proof of [Dr] Theorem 1: the homogeneous exponent is 1−(m+1)c. For s = m+α combine the two [OUTLINE].
- *Controls.* For the k-family D_c is bounded only for c ≤ 1−κ. There s = e = κ/(1−κ), so 1/(1+s) = 1−κ. The condition on c fails exactly at the order of these solutions.

### 2.2 Gain of regularity in the limit
> **Lemma 2 [PROVED HERE].** *Let X be an orbit in 𝒳 for all t ≤ T, with D_c(t) < ∞, and with (2.1) for all t ≤ T, c > 1/(1+s). Then θ is C^∞ in σ on [−ρ(T),0].*

*Proof.*
1. By step 4 and (0.3), the homogeneous part from t′ contributes to |δ|/ℓ^s at most C·e^{(1+s)D_c(t)}e^{−ντ} → 0 for t′ → −∞. So δ is given by the source integral alone. ℓ(t′)e^{Δγ} ≤ Cℓ e^{τ−2Δb} ≤ Cℓe^{2D_c(t)+(1−2c)τ}. Since s < 1, c > ½. The powers of τ from the logarithms do no harm. So |δ| ≤ C(t)ℓlog(1/ℓ).
2. *One derivative.* q = δ/ℓ solves a linear equation with factor e^{Δγ−Δb} ≤ Ce^{2D_c(t)+(1−2c)τ}. Its initial value at t′ is O(log(1/ℓ)+τ), up to powers of ρ(t′) that step 1 already contains. So for fixed ℓ it gives 0 in the limit. Its source S/ℓ converges for ℓ → 0 to W(a_σ-terms) = F₁ of [Lim] (3.1), since θ is continuous. So q converges, uniformly on compact sets. θ is C¹, and ∂_σθ = ∫_{−∞}^t(factor)F₁dt′.
3. *Induction.* If θ ∈ C^m, m ≥ 1, then F_m ∈ C¹, because F_m contains derivatives of order ≤ m−1 only. ∂_σ^mθ = ∫(factor of order m)F_m, and one more σ-derivative has the factor e^{τ−(m+2)Δb}, which converges with the weight ρ^{m+2}. So θ ∈ C^{m+1}. ∎

*The idea in one line:* the order-s part of the field is damped along the cone, so a solution that has existed forever has none.

### 2.3 Recurrent limits with finite lag
> **Lemma 3 [PROVED HERE; input: compactness of 𝒳].** *Let κ₀ = liminf γ(t)/t at a first singular point, and 0 < c < 1−κ₀. There is an ergodic invariant probability measure m on limits in 𝒳, with ∫a_C dm ≤ κ₀, such that m-almost every limit is a limit of rescaled data at times t_n with D_c(t_n) bounded.*

*Proof.*
1. The pair (X(t),D_c(t)) is an orbit of a continuous flow on the compact space 𝒳×[0,∞]. Indeed D(t+τ) = max(D(t)+g(t,t+τ), sup_{t′∈[t,t+τ]}g(t′,t+τ)), g(t′,t) = ∫_{t′}^t(a_C−(1−c)), and ∞ is mapped to ∞.
2. Take t_n with γ(t_n)/t_n → κ₀ and a weak limit m̂ of the empirical measures on [0,t_n]. It is invariant and ∫a_C dm̂ = κ₀.
3. Where D > 0, D′ = a_C−(1−c). Let χ_K be continuous, 0 for D ≤ K and 1 for D ≥ 2K, and Ψ_K = ∫₀^Dχ_K ≥ 0. Then (1/t_n)∫₀^{t_n}χ_K(D)(a_C−(1−c)) = [Ψ_K(D(t_n))−Ψ_K(D(0))]/t_n ≥ −o(1). Let n → ∞, then K → ∞: ∫_{D=∞}(a_C−(1−c))dm̂ ≥ 0.
4. So {D = ∞} has mean a_C at least 1−c > κ₀, if it has positive measure. So {D < ∞} has positive measure, and the mean of a_C there is at most κ₀. Both sets are invariant. Take an ergodic component. ∎

[GB] Proposition 2 (ii) has an invariant measure with small mean of a_C. New here is the finite lag, which carries the regularity.

### 2.4 Theorem 1
> **Theorem 1 [PROVED HERE, given the universal bounds of [NL], [ND]].** *Let f ∈ P have order s ∈ (0,1) near V, that is f ∈ C^s, and let κ₀ = liminf γ/t. If κ₀ < s/(1+s), there is an ergodic invariant measure on rescaled limits of f with mean blueshift ≤ κ₀, and almost every limit is C^∞ in a collar of its past cone (interior side), for all times.*

*Proof.* Choose c with 1/(1+s) < c < 1−κ₀. Lemma 3 gives the measure. For almost every limit D_c(t) < ∞ for all t, and (0.3), (2.1) pass to the limit, since a Hölder bound is closed under local weak convergence. Use Lemma 2. ∎

> **Corollary 1.** *Let e_coll be the infimum of κ/(1−κ), κ = ∫a_C dm, over ergodic measures on limits of data in P that are smooth near the past cone. Then for every f ∈ P of order s ∈ (0,1)*
> (2.2) **liminf γ/t ≥ E/(1+E), E = min(s, e_coll).**
> *For s < ½ one cannot replace s by a larger number: Christodoulou's solutions have f of order exactly e = k²/(1−k²) for 0 < k² < 1/3.*

- *Flat limits.* e_coll includes the flat state with κ = 0, unless it is excluded. For **smooth** data it is excluded, and κ ≥ m₀ > 0 ([GA] Theorem 2, reviewed). For data of order s ∈ (0,1) only limsup a_C ≥ ω₀(s) is known ([ES] 8.2). A linear lower bound for them is OPEN.
- **This resolves the tension in the task.** Over all rough solutions inf e = 0, and each small e needs roughness of order at most e at the cone, or a smooth limit. Smooth limits have e ≥ m₀/(1−m₀) > 0. This is the source of the universal β₀.

---

## 3. The conjecture "E(k) ≥ k"

### 3.1 True in the self-similar class
> **Theorem 2 [PROVED HERE, inputs [SS] Sections 2 to 5 and [C] 1.7, 4.1].** *Let a nonflat self-similar solution have a regular center, and let f = rφ_v be C^s across the past cone, s > 0. If no trapped sphere exists near O, then e ≥ s.*

*Proof.* Let K = k² < 1, κ = K, e = K/(1−K) < s. (K ≥ 1 does not occur, [SS] 5.1.1.) At C the field is w = (analytic curve)+c·p^{e}+higher terms, on each side with its own c, if e is not an integer. f ∈ C^s with s > e forces c = 0 on both sides. So the solution is smooth across C. If e = n is an integer, the expansion contains pⁿlog p with a nonzero coefficient ([C] 4.1.3), so f is not C^s. So the interior is smooth, and by [SS] Theorem (T1) trapped spheres accumulate at O. ∎
- For K ≤ 1/2 the only smooth interior is K = 1/3 ([C] 1.7).
- *Equality* holds for the untrapped members 0 < K < 1/3.

### 3.2 False for echoing solutions, and why
Solution 1 is smooth at its past cone, untrapped, and has e = 0.629 [NUMERICAL]. So E(k) ≥ k is false for k ≥ 1 (and for every s > 0.629), given this number.

*How can it be smooth with small e?*
> **Proposition 1 [PROVED HERE].** *Let an echoing solution have f ∈ C^s on the interior side of C, 0 < s < 1, s > e. Then it is C^∞ near C. Its jets on C are the unique bounded solution of the triangular system: for j > e they are the integrals of the past along C; for j < e they are integrals of the future, for example*
> (3.1) θ_C(t) = −∫_t^∞e^{−(γ(t′)−γ(t))}ζ_C(t′)dt′.

*Proof.* D_c is bounded for c ≤ 1−κ, periodicity gives (2.1) for all past times, and 1−κ > 1/(1+s). Use Lemma 2. Order j has the homogeneous factor e^{γ−jb}. It decays to the future for j > e and to the past for j < e. ∎

So smoothness at C costs nothing for orders above e: these orders relax to the values that the interior dictates. For orders below e, (3.1) says that θ on the cone is tuned to the later outflow. For solution 1 this is one relation, j = 0.

### 3.3 Is the tuning a condition on smooth data? No
> **Proposition 2 [PROVED HERE].** *Let f ∈ P be smooth, with bounded jets ∂_σ^jθ on C along times t_n with γ−jb → ∞. Then the coefficient F_j = lim e^{−(γ−jb)}∂_σ^jθ|_C along t_n is 0. This holds for every such datum, trapped or not.*

*Proof.* The jets are bounded and the factor tends to 0. ∎

> **Corollary 2. The proposed theorem is REFUTED:** *"{F_j = 0 for j < e} is a set of positive codimension in the smooth data" is false.*

*Counterexample.* An open set of smooth data, in C^k, k ≥ 3, converges to K = 1/3 ([GA] Theorem 5, reviewed). There e = ½, channel j = 0 is amplified, and F₀ = 0 on the whole open set.

*Which line fails.* One thinks of F_j as a functional that one can vary at fixed C. For smooth data the exterior jets equal the interior jets at V. A change of the interior moves C, and the new first singular ray is the one on which F_j = 0 again. The case j = 0 is [WG] Proposition 3 (i). That jet conditions carry no information for smooth noise is already [SN] 2.3.2.

*Where the codimension is real.*
> **Proposition 3 [PROVED HERE].** *Let two exterior continuations of one interior, each C^{j+1} from the outside, have equal exterior derivatives of order < j at V and different ones of order j. Then the difference J of ∂_σ^jθ on C satisfies exactly*
> J′ = ((j+1)a_C−j)J, J(t) = J(0)e^{γ(t)−jb(t)}.
> *So if γ−jb → ∞, at most one of the two has bounded jets of order j. For an echoing interior there are ⌈e⌉ such conditions, if e is not an integer.*

*Proof.* In [Lim] (3.1) the source F_j on C depends on jets of order < j and on a_C, ζ_C. These agree. ∎ (`check.py` 4 checks the exponent.)
- So in the space of data with a break at the label V, smooth data at solution n are a set of codimension ⌈e⌉. This is Christodoulou's mechanism, finite order by finite order. Smooth perturbations never see it.

**Relation with growing modes.** "Boundedness of the amplified jets under smooth perturbations" is a condition only if an interior mode grows. Then it is the statement "the coefficients of the growing modes vanish". So the repaired version of the codimension argument **is the growing-mode statement in other words**, and gives nothing without a mode.

### 3.4 Is λ₁ a function of κ and the transversal order?
No such function exists for the leading rate in the known data.

| solution [NUMERICAL] | κ | e | ⌈e⌉ | N | N−⌈e⌉ | λ₁ | largest transversal rate (j = 0) |
|---|---|---|---|---|---|---|---|
| K = 1/3 | 0.333 | 0.50 | 1 | 0 | −1 | none | 0.333 |
| solution 1 | 0.386 | 0.63 | 1 | 1 | 0 | 2.674 | 0.386 |
| (2,1) | 0.550 | 1.22 | 2 | 2 | 0 | 2.564 | 0.550 |
| K = 0.576 | 0.576 | 1.36 | 2 | 1 | −1 | 1.064 | 0.576 |
| solution 2 | 0.661 | 1.95 | 2 | 3 | +1 | 2.877 | 0.661 |
| (3,1) | 0.682 | 2.15 | 3 | 3 | 0 | 2.450 | 0.682 |
| (3,2) | 0.730 | 2.70 | 3 | 4 | +1 | 2.558 | 0.730 |
| (4,1) | 0.758 | 3.13 | 4 | 4 | 0 | 2.370 | 0.758 |
| solution 3 | 0.768 | 3.31 | 4 | 5 | +1 | 3.092 | 0.768 |
| (5,1), (6,1) | 0.805, 0.838 | 4.13, 5.17 | 5, 6 | 5, 6 | 0, 0 | 2.316, 2.275 | as κ |
| solution 4 | 0.825 | 4.70 | 5 | 7 | +2 | 3.213 | 0.825 |

- (2,1) and K = 0.576 have nearly equal κ and the same channels, and rates 2.56 and 1.06. So λ₁ is not a continuous function of (κ, order) of any reasonable form.
- Every transversal rate is at most κ < 1, and λ₁ > 1. On C the mode is driven by the interior. It is not an amplified channel.
- The known identity λ₁ = 1+κ−⟨ℒ⟩ ([WG] 4.5) contains the outflow response ⟨ℒ⟩. This is the information that κ lacks.

**An inequality in the table [NUMERICAL, CONJECTURE].** N ≥ ⌈e⌉−1 in all twelve cases, with equality for the self-similar ones. It is implied by the observed rules n = ⌊e⌋+1 (for m ≤ 2) and N = n+m−1 of [IF]. It is a repackaging of them and no independent evidence.
- *If it were a theorem:* every solution with e > 1 would have N ≥ 1. The problem for echoing solutions would reduce to e ≤ 1.
- *I have no proof.* The transport part alone has exactly the ⌈e⌉ growing rates κ−j(1−κ). The nonlocal part is compact, and a compact perturbation can move eigenvalues across rate 0. No law that prevents this is known. K = 1/3 shows that one channel can turn into the change of the singular ray; this is the "−1".

---

## 4. The reduction for every finite order

> **Theorem 3 [PROVED HERE; inputs [SW] Theorem 3 (c) (so [TR] Theorem A), [Dr] Theorem 1, [GA] Theorem 1 as repaired in [RGA], [RS] Theorem 3].** *Let s > 0. Let 𝒴_s be the closure of the smooth data in C^{j,β}, j+β = s. Suppose that P_R∩𝒴_s has nonempty interior for some R. Then there is a nonempty open set of smooth data such that for each f in it some ergodic measure m on rescaled limits of f has these properties:*
> *(i) 0 < ∫a_C dm ≤ s/(1+s), that is 0 < e(m) ≤ s;*
> *(ii) almost every limit is nonflat, and C^∞ near its past cone on both sides;*
> *(iii) almost every limit has an exterior without trapped spheres, in the sense of [RS] Theorem 3.*

*Proof.*
1. [SW] (3.3) gives an open set of smooth data with κ₀ = liminf γ/t ≤ s/(1+s) < 1.
2. Take c ∈ (0,1−κ₀) and Lemma 3. Almost every limit is a limit at times with bounded D_c. Since f is smooth, [Dr] Theorems 1 and 2 hold for this c and every large m. They give (ii) except "nonflat", and [RS] Theorem 3 gives (iii).
3. *Not flat.* [GA] Theorem 1 is stated with c = ½. Its proof uses c only through D_c′ = a_C−(1−c) < 0 in a quiet phase and through [Dr] Theorem 1, which holds for every c. So for each c there are ω₁(c), L(c) > 0: a phase a_C ≤ ω₁ that starts at a late time with D_c = 0 is shorter than L. Suppose that the flat state has positive weight on {D_c < ∞}. On the flat state D_c falls at the rate 1−c until it is 0. So by invariance D_c = 0 almost everywhere there. So there are late times t_n with D_c(t_n) → 0 and a_C → 0 uniformly on [t_n,t_n+n]. After a bounded time D_c = 0. Contradiction. So almost no limit is flat.
4. *Positive mean.* If ∫a_C dm = 0, a_C ≡ 0 on almost every limit. Then m = 0 on C, and by monotonicity inside C, so the limit is flat. Contradiction. ∎

**Corollary 3.** *Let s > 0. If no nonflat eternal limit of smooth data that is smooth near its past cone and has an untrapped exterior carries an ergodic measure with e ≤ s, then complete null infinity is generic (residual) in 𝒴_s.* This gives (K_s), for every real s > 0.

**What this changes.**

| class | exponents that matter | known untrapped solutions in this range [NUMERICAL] |
|---|---|---|
| f ∈ C^{0,β}, β < 0.629 | (0,β] | **none** |
| f ∈ C¹, φ ∈ C² | (0,1] | **solution 1 only** |
| f ∈ C² | (0,2] | solutions 1, 2 |
| f ∈ C⁴ | (0,4] | solutions 1, 2, 3 |
| f ∈ C^∞ | all | all |

- *Long periods.* If κ = 1−log(2+√3)/H+…, as in [OP] and LADDER (conditional law, numerically supported), e ≤ k means H ≤ 1.317(k+1) to leading order: 2.63, 3.95, 5.27 for k = 1, 2, 3. So at every fixed k only finitely many members of this family remain. All long-period solutions are then outside the problem, with or without a growing mode.
- *By [SW] 2.4*, smooth data that converge to solution 1 are meagre, given its one growing mode (claimed, computer-assisted, not refereed). So for φ ∈ C² the open part is:
> **(U₁) [OPEN].** *For generic smooth data that are interior to P_R in the C¹ topology of f, the rescaled orbit is smoothly precompact, and its limit set contains solution 1 or another terminal echoing orbit with a growing mode.*
 This needs knowledge of solutions with mean of a at most ½ only. It implies generic completeness of null infinity for φ in C² by the argument of [SW] Theorem 2 and 1.9 (smooth data in an open C¹ ball form an open set in C^∞).
- *Passage to C^∞.* Smooth censorship follows from the statement for an unbounded sequence of k, since an open set of smooth data in P_R gives an open C^k ball for some finite k (SYNTHESIS Theorem B). So **smooth censorship = the finite-order problems for all k, each with a bounded range of blueshift.**

---

## 5. Universal and explicit bounds

### 5.1 What the criteria on C give
- *On C alone nothing.* (0.2) with ζ² = a = const solves the laws on C for every constant a > 0. So no positive lower bound follows from the cone laws. This is realized by Christodoulou's solutions for small a.
- *Criterion.* Christodoulou 1993, as he states it in 1999 (math/9901147; text read in [EE] 4.1, not opened by me): if the mass ratio tends to 0 in the whole causal past of a central point, the solution extends. It contains no rate and no explicit mean. For smooth data, [EE] Theorem 2 passes from C to the whole past, and [GA] Theorem 2 gives the linear bound m₀. Both use compactness, so m₀ is not explicit.
- *Upper bounds for any universal constant:* m₀ ≤ 1/3 over all smooth collapses (K = 1/3, proved). Over untrapped smooth collapses: ≤ 0.386 (solution 1, NUMERICAL).
- *Self-similar smooth solutions:* κ ≥ 1/3, with equality for one solution. This is exact ([C] 1.7).
- **An explicit m₀ is not proved.** The first line that fails is the passage from "a small on C for a long time" to "a small in the whole past": a small core can persist for a time for which no explicit decay bound is known.

### 5.2 An explicit bound in the whole past
Let h = ∂_r(rφ), w = r∂_rh. On ingoing rays, with τ = −log r ([EE] (3.1), derived again):
> (5.1) dw/dτ = −(1−2a)w+θ[(1+a)θ²−3a], θ = r^{−1}∫₀^rw dr′.

> **Proposition 5 [PROVED HERE].** *Let a solution exist for all earlier times in the past of C, with regular center, and let w be bounded there. If 2m/r ≤ 0.153 everywhere, it is flat.*

*Proof.* Let A, Θ, ε be the suprema of a, |θ|, |w|, and A < 1/5, Θ > 0.
1. Backward along a ray r → ∞ and τ → −∞. So (5.1) gives ε ≤ Θ·max((1+A)Θ²,3A)/(1−2A). Also Θ ≤ ε.
2. If 3A is the maximum, then 1 ≤ 3A/(1−2A), so A ≥ 1/5. Excluded. So k := ε/Θ ≥ 1 satisfies Θ² ≥ k(1−2A)/(1+A).
3. Let |θ| be close to Θ at some sphere. From (e^σθ)_σ = e^σw, going inward by y: |θ| ≥ Θ[k−(k−1)e^y] for 0 ≤ y ≤ Y = log(k/(k−1)). So ∫θ²dσ over this interval is at least Θ²J(k), J = k²Y−k−½.
4. From ∂_σlog(1+a) = θ²−a: ∫θ² ≤ log(1+A)+AY.
5. So kJ(k)(1−2A)/(1+A)−AY(k) ≤ log(1+A) for some k ≥ 1. Numerically this is false for all k ≥ 1 if A ≤ 0.181 (`check.py` 2; grid in k, and kJ → 1/3 for k → ∞). 2m/r = A/(1+A) = 0.153. (For k = 1 the interval is infinite, and the same estimate on long intervals gives the contradiction.) ∎

- *Mark for step 5:* one scalar inequality checked in double precision on a grid, margin not enclosed.
- *Consistency.* K = 1/3 has sup a ≥ 1/3. Christodoulou's solutions with small k have a small everywhere and w unbounded at C. So boundedness of w, that is one derivative of h at the cone, is exactly what is used. [ES] 2.2 has the similar number 0.159 from another theorem, so the constant is not new in kind.
- It does not bound the mean of a on C.

---

## 6. Controls

| control | expected | result |
|---|---|---|
| Christodoulou's solutions, 0 < K < 1/3 | small e permitted, rough at C | order exactly e; Theorem 2 with equality; Theorem 1 gives nothing, since s = e |
| exceptional self-similar exteriors, K > 1/3 | rough, not untrapped in the sense of regular outgoing cones | excluded by smoothness above e ([SS] 1.4) |
| K = 1/3 | open set of smooth data, trapped | F₀ = 0 on the open set refutes the codimension claim; in Theorem 3 (iii) excludes it |
| solution 1 | untrapped, smooth, e = 0.629 | refutes E(k) ≥ k for k ≥ 1; allowed by Theorem 3 only for s ≥ 0.629 |
| solutions with e large | no role at low order | Theorem 3: absent for s < e |
| SU(2) sigma model, stable and untrapped | κ = 0 on C | the exponent is 0. Theorem 3 (i) says 0 < e, which uses the scalar field equation through [GA] |
| slow drift along the rough family ([Dr] 2.2) | exists for rough data | consistent: order of the data follows e(t); no smooth limit |

---

## 7. The remaining gap to smooth data
1. **Below order 0.629:** show that no untrapped limit, smooth near the cone, has e ≤ s. An explicit value, or a comparison with K = 1/3 or solution 1, is missing. This alone gives (K_s), with no growing mode.
2. **From 0.629 on:** the blueshift cannot do it, because solution 1 exists [claimed elsewhere]. One needs its growing mode and (U₁) at k = 1, and the analogs for each k.
3. **All orders:** growing modes for untrapped solutions of every e, or the inequality N ≥ ⌈e⌉−1 of 3.4 with the case e ≤ 1 treated separately. OPEN.

*Ranking for the next run.* (a) (U₁): classify limits with mean of a at most ½. There D_c is controlled with c near ½ on a recurrent set, all transversal orders j ≥ 1 decay when κ < ½, and the jets are determined by ζ_C alone. (b) N ≥ ⌈e⌉−1 in the self-similar class, where everything is an ordinary differential equation. (c) A linear lower bound for data of order s ∈ (0,1).

---

## 8. Weak points, and search record

**Check first.**
1. *Lemma 1, steps 2 and 5:* the source bound for two rays, and the logarithms of ρ when D_c is large.
2. *Lemma 2, step 2:* the passage ℓ → 0 after t′ → −∞, with ρ(t′) not bounded below. It uses (0.3) with the constant D_c(t).
3. *Lemma 3, step 1:* continuity of the flow at D = ∞, and that a_C is continuous on 𝒳 (uniform convergence of a up to C, [NL] 3.4).
4. *Theorem 3, step 3:* [GA] Theorem 1 for general c. I read its proof and the review, and I did not write the proof again for c ≠ ½.
5. *Theorem 2* rests on [SS] and [C]. The node expansion at non-integer e is standard.
6. *Theorem 3* inherits [SW] Theorem 3 (c) and [TR] Theorem A, which have no referee report. REVIEW_SCALAR_WCC did not exist when I finished.
7. Lemma 1 for s ≥ 1 that is not an integer is an outline. Theorem 3 does not use it, because its data are smooth.
8. The limits in Theorems 1 and 3 are smooth near C. Regularity at the center of the limit is **not** claimed; this is alternative (β) of [SW] 1.4.

**Refuted or abandoned.** (1) The codimension argument (3.3). (2) E(k) ≥ k outside the self-similar class, given solution 1. (3) "Transversal derivatives grow with their order": they are damped. (4) λ₁ as a function of κ and the order. (5) An explicit m₀ from the laws on C: impossible without the center.

**Search** (2027-01-01). Two web searches: blueshift lower bounds and Hölder regularity; regularity of self-similar solutions at the light cone against the exponent. Neither returned a statement like Theorems 1 to 3. The search is short. arXiv, INSPIRE, Zenodo, and GitHub were not queried directly in this run; [SW] 8, [RS] 1.4, and [IF] 2 record earlier queries. **No claim of novelty.** The border k < e for one self-similar background is in Li, arXiv:2508.07655; in this run I opened its abstract page through a summary only, which confirms instability "at all regularities below the threshold" for that family.
*Not opened by me:* Christodoulou 1991, 1993, 1994, 1999; Li's full text; Zheng 2605.16235; 2412.09540 (search summary: echoing exteriors that are smooth on the past cone, interior fill-in open). Their content is used only through the named project files.

**Project files read.** In full: SCALAR_WCC, GROWTH_A, WHY_GROWTH, OPEN_PROBLEM, NOLIMIT, ROUND_SMOOTH. In part: REVIEW_WHY_GROWTH, REVIEW_GROWTH_A, GROWTH_B, EXIT_ECHO, EXIT_SMALL, DRIFT, LIMITS, TRANSFER_2P1, SMOOTHNOISE, SS_EXTERIOR, COUNTING, INDEX_FORMULA, R2, NODUST, LADDER, LONG_PERIOD_EXISTENCE, FAMILY_STRUCTURE (heads). No existing file was changed. No git command was run.

**Files:** `blueshift_bound/check.py`, `check.log` (run inside with `../.venv/bin/python check.py`, a few seconds).

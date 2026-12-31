# Reversed order, snapping, stronger input: three proof patterns applied to the chain (2026-12-31)

One author (AI), one session, no second reader. Scripts and logs: `reverse_order/`.
Levels: **PROVED** (argument here, not refereed); **OUTLINE**; **NUMERICAL**; **FORMAL**; **ASSUMED**; **OPEN**; **REFUTED**.
[L] = ledger ESTABLISHED, [T3] = TOP_DOWN_3, [RT] = REVIEW_TOWERS, [Red] = FULL_WCC_REDUCTION, [Comb] = COMBINE, [LD] = LOCAL_DENSITY, [Unc] = UNCERTAINTY, [SH] = STABLE_HIDDEN. M1′, (C_σ), M4 as in [RT] 2.6 and [T3] 2.4. E = set of data with a finally unenclosed singular TIP with compact trace. Theorem L = "E is meagre".

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Theorem 1.** E is a countable union of **closed** sets, by Cauchy stability alone. No estimate, tower, or scale is used. So Theorem L ⇔ the data outside E are dense | PROVED (2.1) |
| 0.2 | So the Baire step can come first. (C_σ) is not needed for genericity. It is only one tool for the density statement. This statement is Theorem L itself, so no difficulty is removed | PROVED (2.2) |
| 0.3 | **Theorem 2.** The stability theorem on towers holds with the limit set ω(𝒯) in place of its chain component, and with the same entry depth. The proof is shorter: no attractors, no chain recurrence | PROVED (3.1) |
| 0.4 | **M4 can be replaced by a weaker statement M4′.** A perturbation must leave a small neighborhood of ω(𝒯) only **once**. It may return. M4 ⇒ M4′; the converse fails in an abstract example | PROVED (3.2) |
| 0.5 | **Theorem 3.** One can ask for bounds of *all* orders along towers. Then M4 is needed only for limit sets that are compact in C^∞. The two weaknesses balance: the estimate is stronger | PROVED from [RT] (4.1) |
| 0.6 | **Proposition 4.** On a C^∞-compact limit set the exterior is determined by the interior orbit. One needs order M > A/W; this is sharp in a model | OUTLINE without symmetry (4.2) |
| 0.7 | **The interval (¼,1) of the one-ray number B is not repelling.** A stable naked solution has B = 0.307 to 0.369 | NUMERICAL; REFUTED as a principle (3.3) |
| 0.8 | A short pulse cannot supply the density statement in C^∞ | REFUTED, in agreement with [L] 2.1 and [LD] (2.3) |

**Plain meaning.** The order of the proof can be reversed: the step "almost all" needs no estimate. This makes the structure simpler, but the hard step remains. It is to change one bad collapse by a small disturbance. We also found that this step can ask for less. The disturbance must push the collapse away from its repeating pattern only once. It does not matter if the collapse comes back.
**Implication:** one of the three assumed statements for weak censorship (M4) becomes weaker. **Verdict: good for the structure, neutral for the conjectures.**

---

## 1. Tables of candidates

### 1.1 P1, reversed order

| no. | candidate | status |
|---|---|---|
| 1.1.1 | Run the Baire argument first, on closed sets defined without an estimate | **survives**, Theorem 1 |
| 1.1.2 | Theorem L implies (C_σ) cheaply | true, but empty: if E is meagre, the hypothesis of (C_σ) never holds ([RT] Proposition 4). It helps only if Theorem L has a proof without (C_σ) |
| 1.1.3 | M4 implies (C_σ) | refuted here: M4 speaks only about ends with towers. If no unenclosed end has a tower, M4 is empty and (C_σ) can be false |
| 1.1.4 | "Generic ends are hidden" implies M1′ | refuted, M1PRIME 2: many small hidden black holes near null infinity are a counterexample and not a permitted case |
| 1.1.5 | Weak censorship first, then M1′ | true given Theorem L ([T3] 2.4), but circular for the conjecture. It gives M1′ on open sets where censorship is known (near Minkowski space, near Kerr); there both are known |
| 1.1.6 | (C_σ) is needed only on a meagre set, so not at all | partly true: see 2.2. The need moves into the density statement |
| 1.1.7 | "A trapped surface exists" is open, so trapped data are generic | refuted: openness holds, density fails near Minkowski space ([LD] Proposition 2.1). The correct target is "trapped or no singular end" |
| 1.1.8 | A lifetime bound as closed set | holds: lifetimes are lower semicontinuous, so "lifetime ≤ T" is closed. Used in Theorem 1. For Λ_R it is [Red] Theorem A |
| 1.1.9 | Density by a short pulse at a deep scale | refuted in C^∞, 2.3 |
| 1.1.10 | Density by perturbations smooth on the initial slice that use the instability of the background | this is M4 again |
| 1.1.11 | Strong censorship first, weak censorship as a consequence | refuted: T-S uses Theorem L and says nothing on null infinity (M1′ does not occur in it) |
| 1.1.12 | Finite smoothness first, then smooth | refuted as a gain: "smooth" is equivalent to "all large finite s" (FINITE_SMOOTHNESS Theorem 1) |

### 1.2 P2, snapping

| no. | candidate | status |
|---|---|---|
| 1.2.1 | (¼,1) is repelling for B under scaling | **refuted here**, 3.3 |
| 1.2.2 | One small change of the datum forces one change of *fixed* size in the rescaled orbit; exclude this for generic data | **survives**, Theorem 2 and M4′ |
| 1.2.3 | Remove or add one echo; both data naked gives a contradiction | refuted by the sigma model: one echo less is the same solution later in time. On an open set of stable naked data both are naked ([L] 3.1) |
| 1.2.4 | Energy lost per echo adds up to a contradiction | refuted: geometric series, [L] 5.1, 5.5 |
| 1.2.5 | Rigidity of the echo period | refuted as a source: the period is locally constant near a stable solution. No second value is forced |
| 1.2.6 | Small strain at every scale forces zero strain | true and already used: [L] 3.3 (gap 1), EPS_REGULARITY. It gives lower bounds only |
| 1.2.7 | Marginal spheres need 4π of torsion plus shear | already used ([T3] 3.2, rows 8 to 10). It is a gap for spheres and not for solutions |
| 1.2.8 | "Neither hidden nor with a regular future cone" is unstable, so an exterior snaps to one of the two types | holds in the hedgehog family: the border orbit has multipliers 5.21985 and 0.191576 per period ([SH] 5.2). It separates hidden from naked. It does not exclude naked |
| 1.2.9 | At the boundary of an open bad set a threshold solution must exist | IDEA_TOPOLOGY (attempt, line 4: unproved); also no contradiction, since the sigma model has such a boundary |
| 1.2.10 | M1′ ⇔ weak censorship in the reverse direction | see 1.1.5 |

### 1.3 P3, stronger input

| no. | candidate | status |
|---|---|---|
| 1.3.1 | "The good set is a G_δ and contains a dense set of analytic data" is sufficient | the logic **holds**, for Λ_R ([Red]) and now for E (Theorem 1). But X_R contains no analytic data except Minkowski data, 4.3 |
| 1.3.2 | M4 is provable for analytic data | refuted as a principle: the sigma model is analytic, and its stable naked solution attracts an open set. That set contains analytic data. Also the radius of convergence tends to 0 at the end (ANALYTIC 1.2) |
| 1.3.3 | Analyticity gives rigidity of the vertex | partly: C^∞ is sufficient, Proposition 4. No sign for hiding follows |
| 1.3.4 | Bounds of all orders along towers | **survives**, Theorem 3 |
| 1.3.5 | Another dense Baire space Y of data with a finer topology | **survives as an option**, 4.3 |
| 1.3.6 | Lift to higher dimension | refuted: product with a flat torus gives the same equation; other lifts need a Killing field; [L] 3.4, DIMENSION_DIAL |
| 1.3.7 | Conformal compactification | no gain: S1_CONFORMAL stops at the same critical estimate ([L] 5.2) |
| 1.3.8 | Stronger weights at null infinity | refuted: the space with fast tails is meagre in 𝒟 ([L] 6.3) |

---

## 2. P1: the Baire argument first

### 2.1 Theorem 1
X = X_R or 𝒟, Cauchy stability on compact regions, start boxes as in [RT] Lemma 2. *Enclosure* = outer trapped enclosure ([T3] 2.1); its diameter is measured in Ω.
Let β = (𝒰, B̄, 𝒬): 𝒰 ⊂ X closed, B̄ a compact ball in the initial slice H, and 𝒬(y) a compact set of pairs (q,q′) in M(y), q′ ∈ I⁺(q), that depends continuously on y ∈ 𝒰. Let m ∈ ℕ.
> **Z_{β,m}** = *the set of y ∈ 𝒰 for which there are (q,q′) ∈ 𝒬(y) and a future inextendible causal curve η in M(y) through q and then q′, with I⁻(η)∩H ⊂ B̄, such that no enclosure Ω of diameter < 1/m has Ω∩I⁻(η)∩I⁺(q) ≠ ∅.*

> **Theorem 1 [PROVED].** *(i) Each Z_{β,m} is closed. (ii) E is the union of countably many Z_{β,m}. So E is an F_σ. (iii) Equivalent are: Theorem L; the data outside E are dense; no Z_{β,m} has interior. (iv) For x outside a meagre set: if x has a finally unenclosed end in the box β with number m, then every y near x has one in the same box with the same m.*

*Proof.*
1. *(i), the curve.* Let y_k → y in Z_{β,m}, with (q_k,q′_k), η_k. On a subsequence (q_k,q′_k) → (q,q′) ∈ 𝒬(y). Exhaust J⁺(H) ⊂ M(y) by compact sets K_1 ⊂ K_2 ⊂ …, with distance ≥ 1 from K_i to the complement of K_{i+1} for a complete Riemannian metric. By Cauchy stability M(y_k) contains a copy of K_i for k ≥ k(i), and the metrics converge. η_k is inextendible in the globally hyperbolic M(y_k), so it leaves the compact copy of K_i. So its Riemannian length in the copy of K_i is at least i−C. By the limit curve theorem a subsequence converges, uniformly on compact parameter sets, to a causal curve η with infinite length, through q and q′. It is future inextendible in M(y).
2. *(i), the trace.* If z ∈ I⁻(η)∩H, then z ∈ I⁻(η_k) for large k, since ≪ is open. So z ∈ B̄.
3. *(i), enclosures.* Suppose that Ω has diameter < 1/m and a ∈ Ω∩I⁻(η)∩I⁺(q). Then a ≪ η(t) for some t. The set J⁻(Ω∪{η(t)})∩J⁺(H) is compact. So for large k there are Ω_k in M(y_k) with negative expansion on the boundary, diameter < 1/m, acausal and so part of a Cauchy hypersurface (Bernal–Sánchez, as in MARGIN 1.3), and a_k ∈ Ω_k with q_k ≪ a_k ≪ η_k(t_k). This contradicts y_k ∈ Z_{β,m}.
4. *(ii).* Let P be a finally unenclosed TIP with compact trace, with q ∈ P and ε from the definition. Choose q′ ∈ P∩I⁺(q), and a timelike curve η through q, q′ with I⁻(η) = P. Choose 1/m < ε, a rational finite union of balls B̄ that contains the trace, and a box with (q,q′) ∈ 𝒬. Countably many boxes are sufficient by [RT] Lemma 2. Conversely, let y ∈ Z_{β,m}. I⁻(η) is a TIP with compact trace. q ≪ q′ ∈ η gives q ∈ I⁻(η). So it is finally unenclosed.
5. *(iii), (iv).* A countable union of closed sets is meagre if and only if no set has interior. If the complement of E is dense, no Z has interior. If E is meagre, its complement is dense by Baire. For (iv) remove the boundaries ∂Z_{β,m}, which are nowhere dense. ∎

- *Why the pair (q,q′).* With one point q the limit curve can be a null generator through q. Then I⁻(η)∩I⁺(q) can be empty, and the condition is void. The first version of this proof had this error.
- "Trapped" enters only as an open condition. Each open condition on compact regions can replace it.
- *Control.* In the sigma model the sets Z have interior ([L] 3.1). Theorem 1 holds there and gives no contradiction, as it must.

### 2.2 What the reversed order gives
> **(D) [OPEN; equivalent to Theorem L].** *There is a dense set 𝒜 ⊂ X such that each x ∈ 𝒜 is a limit of data y_k for which all singular TIPs with compact trace are enclosed at small scales.* (For one Z_{β,m}: every end of y_k in the box is enclosed at one scale below 1/m, or y_k has no end there.)

1. (C_σ) and M4 together imply (D). (D) implies Theorem L. So for weak censorship the list {M1′, (C_σ), M4} can be written as {M1′, (D)}. **This is not a reduction of difficulty.** By the rule of [T3] 2.9 I do not count it as one statement fewer. It is the local analog of S\* in [Red] Section 5.
2. (D) needs only a **dense** set of x, chosen freely. The proof by contradiction starts with an open set 𝒪 ⊂ Z_{β,m}. In it *every* datum has an end in the same box, not only nonmeagre many. So one may take x special (1.3.5) or generic.
3. The estimate (C_σ) has one remaining use: it gives a compact space in which a perturbation can be constructed or excluded.
4. *What must be constructed for (D)?* Local existence near x and a trapping theorem are sufficient only if the pulse is small on H. This fails, 2.3.

### 2.3 The short pulse, quantified
*The soft fact is correct.* A neighborhood in C^∞ restricts finitely many derivatives. If for each k there is a pulse with C^k size below 1/k, a sequence of such pulses tends to 0 in C^∞. So one needs, **for each k**, a scale s at which the pulse is small in C^k.

To enclose the end at scale s, the change must have size ≥ δ_* in units of s ([LD] 1.2; a theorem under bounded rescaled geometry and a margin). The background can lower the constant δ_*, for example from 1 to 1 − ¼. It does not change the power of s. One scale is sufficient. Size of the metric change on H:

| way to reach size one at scale s | C^k size on H | tends to 0 | level |
|---|---|---|---|
| flat backward spreading | s^{1−k} | k < 1 only (H^k: k < 3/2) | checked, slopes 0.996, −0.002, −1.003, −2.002 (`checks.log`) |
| exterior pulse at a cone with rate κ < 1 | s^{1−k(1−κ)} | k < 1/(1−κ) | [L] 2.1, one derivative added for the metric |
| the same, κ = 0.386 / 0.661 / 0.859 | | k < 1.63 / 2.95 / 7.09 | rates NUMERICAL |
| the same, fixed nonrotating vacuum generator, κ\* ≤ 0 | | k < 1 | [L] 5.7 |
| corrected rate 1 | s | all k | the equality case only (RATE_ONE); no example known |
| smooth growing mode, rate λ > 0 | s^λ | all k | this is M4 |
| background marginal faster than every power | – | all k | [LD] Proposition 1.3; no self-similar example |

**So no pulse works for all k if κ\* < 1.** The reason is one line: pulses lose 1−κ powers of s for each derivative, and a smooth mode loses none. This is the border of [L] 2.1. The estimate for the background is formal without symmetry.

---

## 3. P2: a small change forces a change of fixed size

### 3.1 Theorem 2
Setting of [RT] 2.1 to 2.5. X̂ = compact metric space of rescaled towers, S = shift, 𝒫 = compact space of starts with towers, Γ(y) = towers of y, with closed graph.
> **Theorem 2 [PROVED, given Lemma A of [RT]].** *Let 𝒪′ be open, 𝒪′ ⊂ F_{𝐩,β}. There is a residual G ⊂ 𝒪′ with this property. Let x ∈ G, 𝒯 ∈ Γ(x), V a neighborhood of* **ω(𝒯)** *in X̂, B a neighborhood of 𝒯 in 𝒫, and j₀ such that S^j𝒯 stays in a compact subset of int V for j ≥ j₀. Then every y near x has 𝒯′ ∈ Γ(y)∩B with* **S^j𝒯′ ∈ V for all j ≥ j₀.**

*Proof.*
1. Let 𝒲₁, 𝒲₂, … be all finite unions of sets of a countable basis of X̂, and B₁, B₂, … a countable basis of 𝒫. Put
 Z_{j₀,i,l} = {y ∈ 𝒪′ : some 𝒯′ ∈ Γ(y)∩B̄_l has S^j𝒯′ ∉ 𝒲_i for all j ≥ j₀}.
 It is closed: the condition is closed in (y,𝒯′), and 𝒫 is compact. Let G be the complement of all boundaries ∂Z_{j₀,i,l}.
2. Let x, 𝒯, V, B, j₀ be given, and C ⊂ int V the compact set. X̂∖int V is compact and disjoint from C. So some 𝒲_i covers it and does not meet C. Choose B_l ∋ 𝒯 with B̄_l ⊂ B.
3. x ∈ Z_{j₀,i,l}, and x is not in its boundary. So all y near x are in Z_{j₀,i,l}. Then S^j𝒯′ ∉ 𝒲_i, so S^j𝒯′ ∈ V, for j ≥ j₀. ∎

- *Comparison.* [Comb] Theorem 2 and [RT] Theorem 2′ have the chain component C(𝒯) ⊃ ω(𝒯), and only ω(𝒯′) ⊂ V. Theorem 2 implies both. It is a form of the known fact that a semicontinuous set-valued map is continuous on a residual set. No novelty is claimed.
- *It does not say* that ω(𝒯) is stable for the flow in X̂. It concerns only towers of nearby data.

### 3.2 M4′
> **M4′ [ASSUMED].** *Let x have a finally unenclosed singular TIP with a 𝐩-tower 𝒯, start in int β. Then there are a neighborhood V of ω(𝒯), a neighborhood B of 𝒯, a depth j₀ with S^j𝒯 in a compact subset of int V for j ≥ j₀, and data y_k → x, such that every tower 𝒯′ ∈ Γ(y_k)∩B has S^j𝒯′ ∉ V for* **at least one** *j ≥ j₀.* (One may assume that x is in a given residual set and that ω(𝒯) has no hidden germ.)

> **Corollary [PROVED].** *(C_σ) and M4′ imply Theorem L. M4 implies M4′.*

*Proof.* First part: [RT] 2.6 with Theorem 2 in place of Theorem 2′; step 3 there is not changed. Second part: let V₁ belong to M4. Take V with ω(𝒯) ⊂ int V and V̄ ⊂ int V₁. If S^j𝒯′ ∈ V for all j ≥ j₀, then ω(𝒯′) ⊂ V₁, which M4 excludes. ∎

- **M4′ is weaker in the abstract setting.** Example: a saddle point p whose unstable branch returns to p, with the loop attracting. Let 𝒯 be on the stable manifold. Then ω(𝒯) = {p}, and C(𝒯) contains the loop. Nearby orbits leave V(p) and return again and again. M4 fails, since their limit set lies in C(𝒯). M4′ holds. Control (`loop.log`, damped Duffing equation): for ε = 10⁻² to 10⁻⁸ there are 25, 21, 17, 15 excursions out of the 0.3-ball up to t = 400.
- **What it removes from M4.** Returning orbits (homoclinic and heteroclinic) are no obstacle for a proof by a growing mode. "The branch must not come back near the naked set" is not needed. For one hyperbolic periodic orbit the usual exit argument gives M4′ directly, given a nonlinear theorem near the limit.
- **What it does not remove.** A chaotic limit set with an unstable direction *inside* the set: perturbed towers stay in V ([Comb] 3.5). A set that is really stable. The existence of a growing mode.
- *Controls.* Sigma model: M4′ is false there, as required. Hidden vertices: excluded by "finally unenclosed".

### 3.3 The one-ray number under scaling
B(b) = sup_{x<b} x∫_x^bV ds on the outgoing cone u = const from the center ([Unc] Theorem 1).
> **Proposition 5 [PROVED].** *In an exactly self-similar solution B depends only on y = b/|u|, B = β(y), and β is nondecreasing. So at a fixed rescaled place B is constant under the scaling flow, and at a fixed b it increases to β(∞) as u → 0. If a perturbation has rescaled size e^{λτ}, the change of B at a fixed rescaled place is O(e^{λτ}).*

*Proof.* B is invariant under scaling, and the solution on the cone u is the rescaled solution on the cone −1. Both the range of the supremum and the integral grow with b. The last part is continuity of B in V. ∎

So B has no drift of its own. Every value of β(∞) is a rest point. It is repelling only if the background has a growing mode. **Test on a stable background** (hedgehog solution n = 0, V = αF_s²; N = 0 is NUMERICAL and published; two start offsets agree to the digits shown):

| α | 0.01 | 0.03 | 0.05 | 0.06 | 0.0655 | 0.0688413 (switch) | 0.0725 | 0.1 | 0.15 |
|---|---|---|---|---|---|---|---|---|---|
| exterior | naked | naked | naked | naked | naked | border | trapped | trapped | trapped |
| β(∞), or β at the marginal sphere | 0.0337 | 0.1148 | 0.2267 | **0.3074** | **0.3691** | 0.4297 | 0.4849 | 0.6027 | 0.633 |

- For α = 0.06 and 0.0655 the exterior is proved naked ([SH] Theorem 2), the solution has no growing mode (NUMERICAL), and B lies in (¼,1). Nearby smooth data converge to it. **So (¼,1) is attracting there.** "Generic data leave the middle zone" is false as a principle without the vacuum equations.
- Trapping occurs at 0.485 to 0.633 in this family, far below 1. So the value 1 is not approached.
- Kasner (−1,2,2)/3, generator in the plane of the equal exponents (exact formula): B = 0.0032, 1.29, 144 at t/t₀ = 0.5, 0.1, 0.01. On that hidden vertex B passes through (¼,1) along the cone and is unbounded.
- *Checks:* 2m/r on C is 2α to 3.5·10⁻⁴ or better (interpolation error); the change from naked to trapped lies between 0.0688413 and 0.0725, in agreement with [SH].

---

## 4. P3: stronger input

### 4.1 Theorem 3: bounds of all orders
A *smooth tower* is a tower with (T2) to (T5) for fixed (m,θ,ρ), whose rescaled data are bounded by n_k in H^{2+k}×H^{1+k} for every k ≥ 1. The sequence (n_k) is free.
> **(C_∞) [ASSUMED].** As (C_σ), with a smooth tower.
> **M4_∞ [ASSUMED].** As M4′, for x with a smooth tower 𝒯, where for some level k (depending on x, 𝒯) the sets V, B and the towers of y_k are taken in the space X̂_k with the bounds n₁, …, n_k only.

> **Theorem 3 [PROVED, given [RT] Lemma A at each level k].** *(i) (C_∞) and M4_∞ imply Theorem L. (ii) M4′ (at level 1) implies M4_∞. (iii) Theorem L ⇔ (C_∞) ∧ "data that have a finally unenclosed end with a smooth tower are meagre".*

*Proof of (i).* There are uncountably many sequences (n_k), so the countable union of [RT] 2.6 is not available. Use finite sequences.
1. For a finite sequence σ = (β,m,θ,ρ,n₁,…,n_k) let F_σ be the set of data with a tower that has these bounds. F_σ is closed (Lemma A at level k; the existence time depends on n₁ only). There are countably many σ.
2. Let N be the union of all ∂F_σ and of the sets int F_σ∖G_σ, with G_σ from Theorem 2 at level k. N is meagre.
3. Suppose E is not meagre. By (C_∞) and [RT] Lemma 2 the set of x with a smooth tower of a finally unenclosed end is nonmeagre. Take such an x outside N, with 𝒯 and (n_k). For **every** k, x ∈ F_{σ|k} and x ∉ ∂F_{σ|k}, so x ∈ int F_{σ|k}∩G_{σ|k}. So Theorem 2 holds at x for 𝒯 at every level k. This contradicts M4_∞. ∎
*(ii)* A level-k tower near 𝒯 is a level-1 tower near 𝒯. *(iii)* As [RT] Proposition 4. ∎

- *Gain.* The limit set is compact in C^∞. Each germ has property (M) of [T3] 1.1.1 at every order. All rough examples (RSR) are outside, for every κ. Proposition 4 becomes available.
- *Price.* (C_∞) is stronger than (C_σ). By (iii) it is still implied by Theorem L, so it cannot be false if Theorem L is true. [T3] 3.1 already notes the trade for one σ. New here is that all orders can be used at once without an uncountable union.
- *The value σ = 1 is not the natural one.* Exterior control needs metric order above 1/(1−κ), that is σ > 1/(1−κ)−½: 1.13, 2.45, 6.59 for κ = 0.386, 0.661, 0.859, and σ > ½ for κ\* ≤ 0.

### 4.2 Proposition 4: the interior orbit determines the exterior
Λ = a compact invariant set of rescaled germs, each on P ∪ {0 ≤ w ≤ w₀}, w = distance outside N in rescaled units. Every germ lies on an orbit for all τ ∈ ℝ in Λ. **Hypotheses:** (a) bounds in C^M, uniform in τ; (b) in a wave or double null gauge fixed from P∪N, the part {w ≤ w₁} at τ depends at τ−T only on P ∪ {w ≤ Cw₁e^{−WT}}, W > 0; (c) differences of solutions grow in energy norm at most like e^{AT}.
> **Proposition 4 [PROVED given (a) to (c); OUTLINE for vacuum].** *There is a fixed number j such that for M > j+A/W two orbits in Λ that agree on P∪N for all τ agree also for w ≤ w₁.*

*Proof.* The difference vanishes on the closed set P∪N. So its derivatives up to order M vanish on N. At τ−T, on the part that matters, it is ≤ C(w₁e^{−WT})^{M−j} in energy norm. At τ it is ≤ C′e^{(A−W(M−j))T}. Let T → ∞. ∎
- *Sharp in the model* d_τ+Ww d_w = Ad: w^{A/W} is a bounded solution for all τ (`checks.py`). In the round model this is the exponent κ/(1−κ).
- *Prior forms in the project:* Kasner (CENTER Proposition 5); round scalar field, asymptotic form (SMOOTHNOISE Proposition 1); outline for oscillating solutions (MARGIN 1.4). New: exact equality on limit sets, for any limit set, under (a) to (c).
- *Consequence.* With (C_∞), "ω(𝒯) has no hidden germ" is a property of the **interior orbit** alone. The free exterior of [T3] 3.2 rows 14 and 30 does not occur on limit sets. This does not contradict [L] 3.2: a proof must still compute the smooth continuation, since N alone or N with first derivatives does not decide.
- *What it does not give:* a sign, a trapped sphere, or a growing mode. The sigma model satisfies it.

### 4.3 Analytic data, and other dense spaces
1. *Logic.* If the good set is a G_δ and contains a dense set, it is residual. For Λ_R this is [Red] Theorem A, for E it is Theorem 1. So analytic data are sufficient, **if they are dense in X**.
2. *X_R is the wrong space.* A datum in X_R is a Kerr slice outside a ball. If it is analytic, on a connected slice ℝ³, its development is locally Kerr everywhere. A complete regular slice ℝ³ without a hole has then mass 0. So the only analytic data are Minkowski data [OUTLINE]. Repair: demand analyticity only near B̄, since Z_{β,m} depends only on D⁺(B̄). Density of such data: analytic free data and elliptic regularity for the constraints [OUTLINE].
3. *Finer spaces.* Let Y be a Baire space with a continuous dense embedding in X. If Theorem L fails, some Z_{β,m} contains an open 𝒪. 𝒪∩Y is open and not empty in Y. So the whole argument can run in Y. **Theorem L follows from (C_σ) and M4′ in one such Y** [PROVED, by Theorem 1]. Without Theorem 1 this is false, because E∩Y could be empty. Price: in M4′ the perturbations must be small in Y. For a functional continuous on X some direction in the dense Y is transversal ([Comb] 2.3), so nothing is lost at the linear level.
4. *Does analyticity help with M4 or hiding?* No argument was found. Analyticity in the interior is no constraint on the rates, and controls 1.3.2 apply.

---

## 5. Ranked proposals

**5.1 Replace Theorem 2′ and M4 by Theorem 2 and M4′ in the chain.**
- First theorem: Theorem 2, proved here; it needs a second reader.
- Next test: write the exit argument for one hyperbolic echoing limit with one smooth growing mode, with towers in place of a gauge. The required conclusion is only "one exit from V after j₀".
- *Effect:* M4 is weaker, for weak and strong censorship.

**5.2 Put Theorem 1 at the start of the local problem.**
- First theorem: Theorem 1, proved here; it needs a second reader.
- *Effect:* the hypothesis of (C_σ) and M4′ improves to "every datum of an open set has an end in one box with one number m". One may work in one dense class Y. (C_σ) is then a tool and not a part of the genericity step. No difficulty is removed.

**5.3 Use (C_∞), M4_∞, and Proposition 4 for Problem O.**
- First theorem: verify (a) to (c) of Proposition 4 for vacuum in one gauge, on a limit set with separating cones.
- Test: Kasner and F(ε,c), where the exterior is known.
- *Effect:* Problem O becomes a problem on interior orbits with a determined exterior. The estimate is stronger than (C_σ), so this is a trade.

**Not recommended:** short pulses, removal of echoes, the interval (¼,1), analytic data as such.

## 6. Places where an error is most likely
1. Theorem 1, step 1: the limit curve theorem for a converging sequence of spacetimes. I use it on compact sets that exhaust M(y). The copies of K_i must be compatible for different i.
2. Theorem 1, step 4: a countable family of boxes for pairs (q,q′). [RT] Lemma 2 is stated for compact sets; I apply it to {q,q′} and to a small neighborhood.
3. Theorem 2: Γ has a closed graph only within one box β and one 𝐩. The theorem is stated so.
4. Theorem 3: Lemma A at level k is assumed from [RT]; persistence of regularity is used there.
5. Proposition 4: hypothesis (b) can fail at the equality case of [L] 5.7 and on limit sets where cones do not separate uniformly.
6. No literature search was made. The numerical part uses double precision, no error bounds.

*Read in full:* ESTABLISHED, TOP_DOWN_3, REVIEW_TOWERS, UNCERTAINTY, M1PRIME, MARGIN, STABLE_HIDDEN, INFORMATION, FULL_WCC_REDUCTION, COMBINE, ANALYTIC. *In part:* LOCAL_DENSITY (Sections 0 to 5), FINITE_SMOOTHNESS, SMOOTHNOISE, CENTER, IDEA_TOPOLOGY. RATE_ONE, DIMENSION_DIAL, S1_CONFORMAL only through other files.

**Does any proposal remove or weaken an assumed statement on paper? Yes, one: M4 is weakened to M4′ (5.1, not reviewed). None is removed: the count stays 3 for weak and 6 for strong censorship, and {(C_σ), M4′} can be written as the single density statement (D) only by restating Theorem L.**

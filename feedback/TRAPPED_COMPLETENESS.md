# Does a trapped surface imply complete null infinity? Refutation, referee report, and a corrected statement on the horizon (2027-01-01)

**Link to WCC/SCC:** the candidate corrected form of weak censorship is "a closed trapped surface (plus stated conditions) implies complete future null infinity". This file tests it against the claimed vacuum counterexample of openai/math (commit a2bbc6fd79, family 390) and replaces it by a statement with conditions on the event horizon only. It has no direct consequence for SCC.

**Result:** the candidate statement does not close. It is false as stated, if Paper VI, Theorem 21.8, is correct.
- In that example the trapped spheres lie on the data slice, and null infinity ends at finite Bondi time in every direction.
- No open condition on the data near the trapped surface repairs it (Section 1.4).
- A corrected version is proved here (claimed, not reviewed). Let the development contain a nonempty black region. Suppose that the event horizon has no end at finite advanced time, and that its section areas grow more slowly than the square of the radius. Then null infinity cannot end at bounded retarded time in all directions (Theorem 3.1).
- A second theorem excludes loss in single directions. It needs one more condition on the horizon and a bound on focusing (Theorems 3.4 and 3.5).

**Implication:** the trapped surface is not the useful hypothesis. It gives only a nonempty black region. The useful hypothesis is that no singular end touches the event horizon at finite advanced time. In the claimed counterexample exactly this hypothesis fails. So a corrected WCC should be a statement about the horizon.

**Verdict: bad** for "a trapped surface implies complete null infinity". **Good** for the new goal: the corrected theorem is short, uses no field equation, and agrees with the claimed example on both sides. **Neutral** for WCC from data: the horizon condition is not derived from data.

One author (AI), no second reader. No Lean. Marks: **[P]** proved here (claimed, not reviewed); **[C]** cited, source and number given, statement read; **[I]** inferred from a cited text, short argument given; **[O]** open.
[M1] = M1_ATTACK.md, [CS] = CORRECTED_WCC_STATEMENTS.md, [TS] = TRAPPED_TO_SCRI.md, [SW] = S1_WEAK.md, [VI] = Paper VI. Theorem numbers of [VI] were computed from the source counters. 𝓘⁺ = future null infinity. TIP = terminal indecomposable past set. "Trace" = intersection of a past set with the data slice Σ.

---

## 1. The claimed counterexample

### 1.1 Which mechanism occurs

[M1] Theorem 1 lists three mechanisms for short incoming generators: (1) an end that the chosen trapped region does not cover, (2) a horizon generator that runs to infinity in bounded affine time, (3) focal or crossing points.

| development | mechanism (1) | mechanism (2) | mechanism (3) |
|---|---|---|---|
| [VI] Theorem 10.1 (no black region) | **occurs**, for every incoming front {y = a} | no: there is no trapped region | no: the fronts are regular until they end |
| [VI] Theorem 21.8 (trapped spheres on Σ) | **occurs**, for every finite trapped region Ω | no: the short generators do not meet J⁺(Ω) | no, near the last cut |

*Reasons.*
- [C: VI, Section 10.5.2] The characteristics of a small level {y = a} "run from Σ through the gate to the physical Cauchy horizon u = −1, which they reach only in the extension". The function y does not increase along future causal curves. So the trace of such a generator lies in {y ≥ a}∩Σ, which is compact.
- [I] In 21.8 take a direction that is not on the crease of the last cut. A front generator near that direction is visible until it ends. Every trapped surface is black ([C: VI, Lemma 19.27]). So the past of the generator does not meet Ω. This is mechanism (1). The generators λ_n of mechanism (2) would end on these front generators, so they do not exist.
- The end is a regular point of the Cauchy horizon, not the curvature singularity itself. Mechanism (1) covers both.

### 1.2 Do the hypotheses of the soft theorem hold there?

**Yes.** [I]
- The development is smooth and globally hyperbolic. It is vacuum, so Ric(k,k) = 0.
- Σ = ℝ³ has one asymptotically flat end.
- Each incoming generator meets the outgoing front ([C: VI, Corollary 10.8 (2)] for the domains {u > b}, {y > a}).
- The theorem in [M1] is written for balls. It holds for any exhaustion with smooth connected boundaries, as [M1] remarks. The levels {y = a}∩Σ are such boundaries.
- For 10.1 take Ω = ∅. Then the theorem is true and has no content.

So the example is an instance of the soft theorem, not a contradiction to it.

### 1.3 A trapped surface together with incomplete null infinity: Theorem 21.8

I read 21.8, 21.1 to 21.5, their proofs in 21.2.1 to 21.2.4 and 21.3.2, 19.26 to 19.30, and 19.34.

**Statement [C: VI, Theorem 21.8].**
- *Hypotheses.* A > 0, an ADM energy E > 0, and positive integers n₊, n₋, q₊, q₋, d.
- *Data.* A smooth d-parameter family of vacuum data on ℝ³ with h−(1+2m/r)δ = O(r^{−1.6}) and k = O(r^{−2.6}), with derivatives. All data agree with one fixed datum outside a compact ball.
- *Item 1.* The visible region and the event horizon in the future of Σ, and 𝓘⁺, agree with those of the fixed development. That development comes from Theorem 21.1: "The first arrivals approach a finite last cut uniformly in angle."
- *Item 2.* "Each member of the family has q₊ strictly future-trapped spheres and q₋ strictly past-trapped spheres, all bounding disjoint balls on Σ." Each development has past-incomplete timelike geodesics.
- *Stability.* The spheres persist on a Smooth AF neighborhood. By 21.3 and the last part of 21.5 the finite last cut persists there too.

**In Lean: no.** I searched the comparator files `BlackHoleFormation`, `CauchyHorizonBranching`, `StableNakedSingularities`, and `MultipleVacuumSingularities` for "trap" and "expansion". The only trapped-surface statements are statements of absence (`NoWeakTrap`, `NoTrap`). The nearest formal statement is `twoThresholds`: for B < b < C the black region has interior, and the last Bondi time is finite in every direction. It refutes "a black region implies complete null infinity", not the version with a trapped surface.

**Check of the logic of 21.8.** I found no gap in these steps. The input developments were not verified.
1. *The change is invisible.* The ball R is strictly black in the old development (21.2). The part J⁺(Σ)∖J⁺(D) of a maximal development depends only on the data off D. Visible points have pasts that miss R. So the collar of 𝓘⁺ is the same.
2. *The last cut does not move.* [I, second argument] Let z be a regular point of the old Cauchy horizon near the last cut. Points near z lie in the common part, by 21.3, proof. Their pasts contain curvature peaks with |𝒦| → ∞, which also lie in the common part. If z were a point of the new development, J⁻(z)∩J⁺(Σ) would be compact with unbounded curvature. So z is not in the new development.
3. *The spheres stay trapped.* The insertion approximates prescribed data on a compact set up to a constant scale (21.5). Strict signs of both expansions persist.
4. *Consistency.* The spheres lie in the black region, as they must.

**Agreement with the parallel reading.** [CS] Section 3.2 reports the same. I confirm it.

**Christodoulou's 1999 test for 21.8.** [I] Corollary 10.8 is stated only for Theorem 10.1. Its part 3 extends to 21.8:
- For small a the part of {y = a} near the last cut lies in the common region, and u < φ(ω) ≤ max φ there.
- If D contains a large fixed ball, take the point of Σ∖D where y is largest. Its incoming generator stays on the front. Its length after the outgoing front is at most C(max φ − min_B u).
- The bound needs Nu ≥ c along {y = a} up to the cut. I read this estimate in Section 10.5 for 10.1, and not for the class of Section 19.

### 1.4 No local condition at the trapped surface repairs the statement

> **Proposition 1.1 [P, given VI 21.2 to 21.5].** *Let B be a compact ball in ℝ³. Let 𝒞 be a condition on vacuum data on B that is open in some C^k and does not change under constant rescaling of the metric. Suppose that some smooth asymptotically flat vacuum data on ℝ³, in the Smooth AF class and without global Killing initial data, satisfy 𝒞 on B. Then there are smooth vacuum data on ℝ³ that satisfy 𝒞 on a ball and whose null infinity ends at finite Bondi time in every direction.*

*Proof.* Insert the data into a strictly black ball by 21.5. The scaled inserted data are as close as required on B, so 𝒞 holds. By 21.3 the boundary 𝓘⁺ and its last cut do not change. ∎

- So "S is strictly trapped", "S encloses a region with a large mass or area ratio", and "the data are close to Kerr in a large ball around S" do not suffice. Any such condition C must concern the exterior or the horizon.
- *Trapped spheres without past-trapped spheres.* Proposition 21.5 permits insertion of one future-trapped sphere alone. So past-trapped spheres are not needed for the refutation.
- *Past completeness as condition C.* **[O]**, and I do not expect it to help. The paper needs a past-incomplete development only because it also inserts time-reversed examples. A small inserted trapped sphere can come from incoming waves of small scale ([C: VI, Theorem 11.3 (2)] gives a past-complete source of such data). Past completeness after insertion is not proved there.

### 1.5 A second route: superposition

- *Cone gluing.* [TS] Proposition 5 uses Carlotto–Schoen, arXiv:1407.4766, to place a distant trapped surface beside a visible singular end, for Einstein–scalar data. The data stay exact inside a cone. A signal from the other body cannot reach the opposite direction before the last cut.
- *In vacuum.* [I, outline] Theorem 10.1 contains data with an exact Schwarzschild end. So the same construction applies, with the estimates of [VI] Section 10.1 in the strip u₁ ≤ u < u_last. It gives a trapped surface and loss of 𝓘⁺ in an open set of directions. I did not check the strip estimate in detail.
- *Point gluing is not sufficient by itself.* Chruściel–Corvino–Isenberg, arXiv:1004.1355, Theorem 1 [C], keeps each chosen *compact* region exact and changes the data just outside it. That changed end lies in the past of 𝓘⁺ near the last cut. So one needs stability of the visible end, and not only domain of dependence. Obstruction-free annular gluing (arXiv:2308.13031, abstract read) has the same limit.
- *What this route shows.* The trapped surface and the singular end can be far apart in the data. Theorem 3.1 says what must then occur later: if the last cut is finite in every direction, the event horizon meets a singular end.

**Answer to the question of the task:** yes, both bodies can coexist, and the statement must be local to the singular region or to the horizon.

---

## 2. Referee report on M1_ATTACK, Section 4 and Theorem 3

### 2.1 Verdict by statement

| statement | verdict |
|---|---|
| Lemma 1 | holds |
| Theorem 1 (three mechanisms) | **holds**. I checked each step |
| Theorem 1° | holds |
| Corollary 1 | holds after one change: ρ is continuous, but no Lipschitz bound is proved. Read "dρ(k) ≤ C·E" as a bound on the upper Dini derivative |
| Theorem 2 (area) | holds. Step 4 needs the argument in 2.4 |
| Corollary 2 | holds if "(1) does not occur" refers only to generators that end before length A |
| Corollary 3 | holds, but its hypothesis is not derived from symmetry (2.5) |
| Proposition 3 | holds; one repair in the compactness argument (2.4) |
| The reading of Proposition 3 in [M1] 4.4 | **wrong** (2.3) |
| Theorem 3 | the implication holds. **Its hypothesis (F) fails in Schwarzschild** (2.2) |

### 2.2 Main gap: hypothesis (F) is never satisfied in the basic example

(F) asks that every inextendible null geodesic of finite affine length with compact trace closure, which is a generator of some C_{c_n} or of ∂J⁺(Ω), has a past that meets Ω.

> **Proposition 2.1 [P].** *Let the exterior and the black hole interior for all late advanced times be Schwarzschild, for example in spherical dust collapse. Then (F) fails for every finite union Ω of outer trapped regions and every sequence c_n → ∞.*

*Proof.* Inside the horizon use t and r\* with r\* → −∞ at r = 2m and r\* = 0 at r = 0. The future-directed null coordinates are v = t+r\* and w = r\*−t.
1. Ω is compact and lies in r < 2m. Its future meets late r = 0 only in a bounded interval of t, since w ≥ min_Ω w there.
2. The incoming radial generator of C_c reaches r = 0 at t = v(c), which tends to ∞. Its past lies in w < −v(c). For large c it does not meet Ω. So (F) fails for generators of C_{c_n}.
3. A generator of ∂J⁺(Ω) never has a past that meets Ω ([M1], step 4). Some generator is inextendible, by Penrose's argument. It ends at r = 0 at finite advanced time. So (F) fails for generators of ∂J⁺(Ω) too. ∎

*Consequence.* Theorem 1 is not harmed: its premise (short generators for c_n → ∞) is false in Schwarzschild. But "one Ω excludes (1), (2), (3)" cannot be used as a criterion for completeness in this form.

*Repair [P].* Replace (F) by **(F_A)**: no generator of C_{c_n} that ends within affine length A after C₀⁺ has a past disjoint from Ω; and no limit of generators λ_n of ∂J⁺(Ω) that end at points q_n ∈ γ_n with ρ(q_n) = c_n, within length A, has compact trace. The proof of Theorem 1 uses only this. In Schwarzschild (F_A) holds, because no generator ends early. Theorem 3 stays true with (F_A).

*The same defect occurs elsewhere.* The statement EX in [CS] 6.4 assumes that every future-incomplete causal geodesic from Σ meets J⁺(Ω) for one compact Ω ⊂ Σ. By step 1 above it fails in the same spacetimes: a late infalling geodesic reaches r = 0 outside J⁺(Ω). The repair is to replace J⁺(Ω) by the whole black region. Section 3 does this.

### 2.3 "No finite Ω works for all c" does not mean infinitely many holes

[M1] 4.4 says that the failure of uniformity in c is "the known case 'infinitely many small black holes'". By Proposition 2.1 no finite Ω works for all c in Schwarzschild, with one black hole. So the exact form given there does not isolate that case. The correct object is a closed future set that is not generated by a compact set, for example the black region.

### 2.4 Smaller gaps, with repairs

1. *Theorem 2, step 4 (focal points have measure zero).* Write Φ(y,s) for the outgoing normal map of ∂Ω, and f for a local defining function of C_c near q. The set {f∘Φ = 0} is a smooth surface, since the generators are transversal to C_c (step 1 there). Project it to ∂B_c along the generators of C_c. At a focal point the kernel vector of dΦ is tangent to this surface, so the point is critical for the projection. By Sard's theorem the image has measure zero. ∎
2. *Theorem 2, step 2.* The case q(z) = q(z′) must be excluded separately. It is a crossing point of C_c inside M, so both generators leave C_c there, against the hypothesis on G.
3. *Proposition 3.* A limit of curves parametrized by length need not be parametrized by length. Use the closure of the set in the topology of locally uniform convergence. Its elements are still parametrizations of inextendible causal curves with the same trace condition.
4. *Theorem 1, setting.* "Each generator of C_c meets C₀⁺" is an assumption on the exterior. It is clear for exact Kerr ends. For the decay class of [VI] it is part of the conclusions there.

### 2.5 External theorems, compared with their use

| source | opened? | comparison |
|---|---|---|
| Dafermos, gr-qc/0403032, Theorems 1 and 2 | yes | Hypotheses: spherical symmetry, bounded mass on the initial slice, null energy conditions, 𝓘⁺ nonempty, extension principle ΣT′, and a trapped or marginally trapped sphere. [M1] cites them correctly. Theorem 2 there needs only "𝒬∖J⁻(𝓘⁺) ≠ ∅", that is, a black region. [M1] Corollary 3 assumes absence of early focal points and of uncovered ends. It is a remark on structure and does not reprove Dafermos's theorem |
| [VI] Theorem 21.8 | yes | the use in [M1] 4.5 is correct |
| Chruściel–Corvino–Isenberg, 1004.1355, Theorem 1 | yes | not used in [M1]; see 1.5 |
| Raychaudhuri, causal theory (Hawking–Ellis) | the book was not opened | each step used was re-derived here |
| [SW] 3.1, 3.3; REVIEW_M1 Section 5; [W] Lemma 3.1, Proposition 3.2 | [SW] read, the others in part | internal reports. They enter Proposition 4 and the second form of Theorem 3 only. Not refereed here |
| stability theorems in the table of [M1] Section 3 | no | they do not enter Theorems 1 to 3. Not checked in this run |

---

## 3. The corrected statement: conditions on the horizon

**Idea.** Dafermos's proof uses two facts about the horizon: "H cannot terminate before reaching i⁺", and r ≤ 2M_f on H. I use the analogs without symmetry: the horizon has no end at finite advanced time, and its section areas are not as large as the sky.

### 3.1 Setting

(M,g) is globally hyperbolic, with a connected, noncompact, smooth spacelike Cauchy hypersurface Σ. No field equation and no energy condition is used in Theorems 3.1 and 3.2.

**Far region.** There is a continuous function y: J⁺(Σ) → (0,y₀] (an inverse advanced time) such that:
- y does not increase along future causal curves, and {y ≥ a}∩Σ is compact for each a > 0;
- on {y < y₀} there are a smooth function u (retarded time), a future null field N, and a future timelike field X, with y smooth and
 Ny = 0, Nu ≥ c > 0, Xu ≥ 0, |X log y| ≤ C;
- u is bounded below on {a ≤ y < y₀} for each a > 0;
- for a < y₀/2 the set {y = a}∩Σ is a sphere, and the metric on {y = a} satisfies g ≥ c₀a^{−2}Π\*γ. Here Π is the projection along N to S², and γ is the round metric.

**Finite last time in all directions** means: u ≤ U < ∞ on {y < y₀}.

*Comparison with the papers.* [I] The strip metric y^{−2}h, h = 2f du dy + σ(dθ−b du)², has these properties for u ≤ U, with N = ∇_h y. [C: VI, Sections 10.1.4, 10.5.2] give monotonicity, the bounds for Nu, and regularity up to y = 0. Minkowski space satisfies them on each {u ≤ U}.

**Future set.** F ⊂ J⁺(Σ) is closed in M, nonempty, and J⁺(F) = F. H := ∂F. The main example is F = J⁺(Σ)∖I⁻(𝓘⁺), the black region. Then H is the event horizon, apart from points on Σ.

**Conditions on H.**
- **(H1) No end at finite advanced time:** H∩{y ≥ a} is compact for every a > 0.
- **(H2) Area:** liminf_{a→0} a²·Area(H∩{y = a}) = 0. Area is the two-dimensional measure of the degenerate metric of {y = a}. For spacelike sections it is the usual area.

In Schwarzschild and in Kerr (|a| < m), (H1) and (H2) hold, and the area is bounded. (H2) is much weaker: it permits every growth o(r²).

### 3.2 Main theorem

> **Theorem 3.1 [P].** *In the setting 3.1 let F satisfy (H1) and (H2). Then u is not bounded above on {y < y₀}. In words: if a black region exists, its horizon has no end at finite advanced time, and its area is o(r²), then null infinity does not end at bounded retarded time in all directions.*

*Proof.* Suppose u ≤ U.

*Step 1: a family of observers.* For 0 < ε ≤ 1 put T_ε = N+εX on {y < y₀}. It is future timelike. Join it on {y₀/2 ≤ y < y₀} to any future timelike field of M by a cutoff; timelike cones are convex. Each inextendible integral curve meets Σ exactly once. Let τ_x be the curve from x ∈ Σ.
For compact K ⊂ Σ there is m_K > 0 with y ≥ m_K on all τ_x, x ∈ K. Indeed, as long as y ≥ y₀/2 there is nothing to prove. After y < y₀/2 one has T_ε u ≥ c and T_ε log y ≥ −εC. The value of u is bounded below at the entry into this part, and u ≤ U. So log y decreases by a bounded amount.

*Step 2: all observers enter F.* Let L = {x ∈ Σ : τ_x meets F}.
- L is not empty, since F is not empty and the curves cover J⁺(Σ).
- L is open. If p ∈ τ_x∩F, later points of τ_x lie in I⁺(F), which is open and contained in F.
- L is closed. Let x_n ∈ L, x_n → x, and let p_n be the first point of τ_{x_n} in F. Then p_n ∈ H and y(p_n) ≥ m > 0 by step 1. By (H1) a subsequence converges to p ∈ H. The curve backward from p meets Σ at the limit of the x_n, which is x. So x ∈ L.
Hence L = Σ.

*Step 3: incoming null rays enter F.* Let y(x) = a < y₀/2. By step 2 the curve of T_ε from x has a first point p_ε ∈ H, and y(p_ε) ≥ a·e^{−C′ε}. Let ε → 0. By (H1), p_ε → p ∈ H on a subsequence, and y(p) = a. The curves of T_ε backward from p_ε converge to the curve of N backward from p. So p lies on the curve of N from x. Therefore every generator of {y = a} from {y = a}∩Σ meets H∩{y = a}.

*Step 4: area.* So Π maps H∩{y = a} onto S². By g ≥ c₀a^{−2}Π\*γ, Area(H∩{y = a}) ≥ 4πc₀a^{−2} for all small a. This contradicts (H2). ∎

**Corollary 3.2 (trapped surfaces) [P, given the cited lemma].** *Let the development contain a closed trapped surface S ⊂ J⁺(Σ), let trapped surfaces be invisible, and let the event horizon satisfy (H1) and (H2). Then null infinity does not end at bounded retarded time in all directions.*
*Proof.* S lies in the black region F, so F is not empty. ∎ Invisibility of trapped surfaces: [C: VI, Lemma 19.27] for that class; [TS] Lemma 1 under its assumptions. A separate run treats it.

**Limit of the theorem [I, outline].** Suppose that the last time is finite only over a connected open set 𝒪 ≠ S² of directions. Steps 2 to 4, applied over 𝒪, suggest an alternative: either all observers far out over 𝒪 enter F, which (H2) excludes, or none does. In the second case these directions see only singular ends, and no horizon is between them and the ends. Theorem 3.1 does not exclude this case. Section 3.4 treats it.

### 3.3 What condition (H1) means

> **Proposition 3.3 [P].** *Let F be the black region. If H∩{y ≥ a} is not compact, there is a future inextendible causal curve λ with y ≥ a on λ and I⁻(λ) ⊂ I⁻(𝓘⁺). It is a limit of causal curves from Σ to points of H. So a singular end with compact trace lies in the visible region and is a limit of horizon points.*

*Proof.* Take p_n ∈ H∩{y ≥ a} without accumulation point. Join them to Σ by causal curves. These start in the compact set {y ≥ a}∩Σ. A limit curve λ is future inextendible. Each point of λ is a limit of points in J⁻(p_n), which lie in the closure of I⁻(𝓘⁺). So points in the chronological past of λ are in the open past set I⁻(𝓘⁺). Monotonicity of y gives y ≥ a. ∎

- So (H1) is weaker than "no singularity is visible". It excludes only visible ends **that touch the horizon**.
- **Consequence [P].** *If the last time is finite in all directions, a black region exists, and (H2) holds, then the event horizon touches a visible singular end at finite advanced time.* A black hole and a visible singularity that ends null infinity in every direction cannot stay apart.

### 3.4 Loss in single directions

Now use the notation of [M1]: domains B_c with connected smooth boundary, C_c the future boundary of D⁺(B_c), ρ(p) = max r on J⁻(p)∩Σ, and (H1) in the form "H∩{ρ ≤ c} is compact for every c". Assume F∩Σ ⊂ B_{c₀}.

> **Theorem 3.4 (the exterior is regular) [P].** *Let (H1) hold, and let c > max(c₀, inf_H ρ). Suppose that no point of H∩{ρ = c} is a focal point or a crossing point of C_c. Then:*
> *(a) every generator of C_c enters F, and it has no focal or crossing point before;*
> *(b) the region {ρ ≤ c}∖int F in J⁺(Σ) is compact. So every future inextendible causal curve that stays in {ρ ≤ c} enters F: no singular end with compact trace outside F occurs at advanced time ≤ c.*

*Proof.*
1. *H meets {ρ = c}.* ρ is continuous, by compactness of J⁻(p)∩Σ and openness of I⁻(p). H is a closed achronal hypersurface without edge. Project it to Σ along a timelike flow. The projection is injective, continuous, and open. If ρ were bounded on a component K of H, K would be compact by (H1), and its image would be open and compact in Σ. This is impossible, since Σ is connected and noncompact. So ρ is unbounded on each component. It takes the value c on the component where inf_H ρ is attained.
2. *Generators.* If q ∈ H and ρ(q) = c, then q ∉ Σ, q ∈ J⁺(∂B_c), and q ∉ I⁺(Σ∖B_c), since otherwise ρ(q) > c. So q lies on a generator γ_z of C_c. Let G be the set of z ∈ ∂B_c such that γ_z reaches F while it is on C_c. Then G ≠ ∅.
3. *G is closed.* Let z_n → z, z_n ∈ G, with first points q_n ∈ H∩{ρ = c}. This set is compact, so q_n → q on a subsequence. The affine parameters stay below the lifetime of γ_z, since an inextendible causal curve leaves every compact set. So q ∈ γ_z, and γ_z is on C_c up to q.
4. *G is open.* Let z ∈ G. After its first point in F the generator stays in F. It cannot stay in the compact set H∩{ρ = c}. At its last point q′ there before it leaves this set it is still on C_c, and q′ is not a focal or crossing point. Near such a point C_c is a smooth null hypersurface ruled by the nearby generators. (Nearby points of C_c lie on generators that converge to γ_z, and a topological hypersurface inside a smooth one is open in it.) So γ_z enters int F while it is on C_c, and nearby generators do the same.
5. ∂B_c is connected. So G = ∂B_c. An earlier focal or crossing point would remove the generator from C_c before it reaches F. This is (a).
6. *(b)* Let F′ = F∪J⁺(Σ∖int B_c). Its boundary consists of Σ∖B_c and of a closed subset of (H∩{ρ ≤ c})∪(C_c∖int F). The last set is compact by (H1) and (a). So the projection of ∂F′ to Σ is open and closed, hence all of Σ. Then J⁺(Σ)∖int F′ lies between Σ and a continuous compact graph over B̄_c, and it is compact. An inextendible curve leaves this set, so it enters int F′. A point of int F′ outside F lies in I⁺(Σ∖int B_c) and has ρ > c. So if ρ ≤ c on the curve, it enters F. ∎

**Meaning.** Regularity of the horizon at advanced time c gives regularity of the whole exterior up to advanced time c. No estimate in the exterior is assumed.

> **Theorem 3.5 (lengths) [P].** *Let the hypotheses of Theorem 3.4 hold for a sequence c_n → ∞. Let √j be the square root of the area ratio along γ_z, starting at 1 on ∂B_{c_n}. Assume for a fixed A:*
> *(Φ) −(√j)′ ≤ K/c_n along each γ_z up to F or up to affine length A after C₀⁺, and √j → ½ at C₀⁺, uniformly.*
> *(a) If Area(H∩C_{c_n}) = o(c_n²), the fraction of directions whose generator is shorter than A tends to 0.*
> *(b) If √j ≤ ½−δ_n on H∩C_{c_n}, with c_nδ_n → ∞, every generator is longer than A for large n. If this holds for every A, null infinity is complete in the sense of Christodoulou (1999).*

*Proof.* If γ_z reaches F within length A, then √j ≥ ½−o(1)−KA/c_n at that point. For (a) the map from ∂B_{c_n} to H∩C_{c_n} is injective with Jacobian j. So the exceptional set has area at most 16·Area(H∩C_{c_n}) for large n. Divide by the area of ∂B_{c_n}. For (b) this contradicts √j ≤ ½−δ_n once c_nδ_n > KA+o(c_nδ_n); here the error at C₀⁺ must be o(δ_n). By Theorem 3.4 each generator stays on the front at least until F. ∎

- (Φ) is the bound on focusing. [SW] Theorem 2 claims that in vacuum it fails at most on a solid angle O(M/c), for cones without focal points. That result has no referee, and I did not adapt it to cones that stop at H.
- Condition (b) is the gap condition of [TS] 6.2. In Kerr √j ~ r₊/c on the horizon.

### 3.5 How the conditions exclude the three mechanisms

| mechanism of [M1] | excluded by | where the condition lives |
|---|---|---|
| (1) uncovered singular end | (H1), if the last time is finite in all directions (3.1). (H1) and no focal or crossing point on H, in general (3.4) | horizon |
| (2) horizon reaches infinity in bounded retarded time | (H2) for all directions; the gap condition for single directions | sections of the horizon |
| (3) focal or crossing points | no such point on H∩C_c gives none before H (3.4) | horizon |

---

## 4. Tests of the corrected statement

### 4.1 Against the claimed counterexample

- *Theorem 10.1:* F is empty. Theorem 3.1 does not apply. The hypothesis F ≠ ∅ is necessary.
- *Theorems 21.1 and 21.8:* F ≠ ∅, and the last cut is finite in every direction. The theorem predicts that (H1) or (H2) fails.
 - (H2) holds just above the threshold B: the area at depth y is J_b/y·(1+o(1)) ([C: VI, equation (birth-area), Section 19]), so y²·Area → 0.
 - So (H1) must fail. **The paper says so.** [C: VI, proof of Proposition 19.30 and the text after it] "Just above birth the *entire* horizon section near the cut is an open disk." Its two limiting edge rays "come from the cap and are deleted". So H∩{y = a} is an open disk whose edge lies on the Cauchy horizon, and it is not compact.
 - [C: VI, 19.34] says that sections by Cauchy surfaces are compact. This is no contradiction: {y = a} is not a Cauchy surface.
- *Phase b > C:* the exterior settles to Kerr, the late horizon is complete as a set, and 𝓘⁺ is complete. This agrees.
- *Phase b = C:* one generator of the horizon is missing ([C: VI, Proposition 19.29]). So (H1) fails, and 𝓘⁺ is complete. **(H1) is sufficient and not necessary.**

### 4.2 Search for counterexamples to the corrected statement

| attempt | outcome |
|---|---|
| black hole inserted in a strictly black ball (21.8) | (H1) fails, as above |
| distant black hole beside a visible end | if the last time is finite in all directions, (H1) fails by the theorem. If it is finite only in some directions, Theorem 3.1 permits it. Then Theorem 3.4 says: for each large c, (H1) fails or a crossing point of C_c lies on H |
| two black holes that separate forever | 𝓘⁺ can be complete. The hypothesis of 3.4 (no crossing point on H) can fail. Theorem 3.1 still applies |
| F too small (F = J⁺(Ω) in Schwarzschild) | (H1) fails, since generators end at r = 0. The theorem is true but empty. One must use the black region |
| horizon that reaches infinity in all directions in bounded time | permitted by (H1), excluded by (H2). I know no vacuum example. Whether (H2) is necessary is **open** |

### 4.3 The corrected form of weak censorship

> **Horizon form of WCC [O].** *For generic smooth asymptotically flat vacuum data with nonempty black region, the event horizon satisfies (H1) and (H2).*

**This is false as a generic statement, if [VI] is right:** the phase B < b < C is open and violates (H1). So it can hold only on a smaller class. The true statement is the implication, Theorem 3.1. In one sentence:

> **Corrected statement.** *A trapped surface gives a black region. If no visible singular end touches the event horizon at finite advanced time, and the horizon area is o(r²), then null infinity does not end at bounded retarded time in all directions.*

**Conditions on the data.**
- Data close to Kerr up to and beyond the horizon: stability theorems for the exterior give completeness directly. Nothing new follows here.
- Conditions near S only: excluded by Proposition 1.1.
- A condition on the data that implies (H1) for large data: **[O]**. I found none.

---

## 5. What is proved, conditional, and open

| item | status |
|---|---|
| "trapped surface implies complete 𝓘⁺" is false in vacuum | conditional on [VI] 21.8; not in Lean; the last steps were checked here |
| the same with a condition near S | conditional on [VI] 21.2 to 21.5 (Proposition 1.1) |
| "black region implies complete 𝓘⁺" is false | conditional on [VI] 19.1; formal statement `twoThresholds` exists; no outside kernel check of it is known |
| [M1] Theorems 1, 2 | hold, with the repairs in 2.4 |
| [M1] Theorem 3 | the implication holds; (F) must be replaced by (F_A) |
| Theorem 3.1, Proposition 3.3 | claimed proved; only causal theory and the far-region setting 3.1 |
| Corollary 3.2 | conditional on invisibility of trapped surfaces |
| Theorem 3.4 | claimed proved; only causal theory |
| Theorem 3.5 | claimed proved under (Φ) |
| (H1) from data, or for a generic class that avoids the phase B < b < C | open |
| (H2) for vacuum horizons; removal of (H2) | open. An area bound by mass would be more than enough |
| loss of 𝓘⁺ in some directions only, without the crossing-point condition | open |
| past completeness as condition C | open; not expected to help |

## 6. Weak points and search record

1. *Setting 3.1.* The far region is assumed up to the last time, with uniform bounds. If null infinity ends without such bounds (an infinite blueshift far out), Theorem 3.1 does not apply. In the claimed examples the bounds hold by [VI].
2. *Theorem 3.1, step 3,* uses (H1) for a value slightly smaller than a. This is included in "every a".
3. *Theorem 3.4, step 4* is the longest step. A referee should check the structure of C_c near a point that is neither focal nor crossing.
4. *Use of [VI] Section 19 for (H1).* I read the text on the open disk and the proof of 19.30. I did not verify the lemma on the crease arc (label `lem:lens-arc`) that it uses.
5. *Scope of reading.* I did not verify the construction of the spacetimes in [VI].

**Search (2027-01-01).** arXiv, three abstract queries. One returned only Dafermos gr-qc/0403032. Two returned nothing, and I did not test whether those queries were well formed. Web, two queries. They returned Królak–Rudnicki (Int. J. Theor. Phys. 1993, censorship if singularities are preceded by trapped sets) and gr-qc/0606007 (horizons with incomplete generators); I read search summaries only. I did not find Theorems 3.1 or 3.4 stated. The coverage is weak. **No novelty claim.**

**Files.** This report is the only file written. Downloaded texts were deleted.

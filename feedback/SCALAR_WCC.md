# Weak censorship for generic smooth data in the spherically symmetric scalar model: one proof attempt from end to end (2027-01-01)

> **Review (2027-01-01).** See `REVIEW_SCALAR_WCC.md`. The finite-regularity theorem holds in a corrected statement: the quantity is d_r(r phi) in the closure of smooth functions in C^{0,beta}, together with the AC norm; "phi in C^{1,beta}" is false at the center; "generic" means residual; the statement that density is equivalent to a blueshift bound (K_beta) is too strong. Liu-Li is arXiv:1710.02922. `BLUESHIFT_BOUND.md` refutes the codimension argument proposed for higher regularity.

**Link to WCC/SCC.** Weak cosmic censorship for generic SMOOTH data in the spherically symmetric Einstein-scalar model is open in the literature. Christodoulou proved it for data of bounded variation, where the generic perturbation is rough. It is the model case of the stability statement that blocks both conjectures in vacuum. A complete proof in this model would be the template for vacuum. This report assembles the campaign's results into one proof attempt and attacks the weakest link.

**Result.** The smooth statement is **not proved**. The chain now has two open links in place of a classification of all limit sets.
1. **Theorem 1 (PROVED HERE).** The smooth data that converge to echoing solutions with N ≥ n growing modes lie in countably many closed pieces, each of them locally a Lipschitz graph over a complement of an n-dimensional space. So a generic family of smooth data with fewer than n parameters contains **none** of them. Among the data that converge to echoing solutions, a generic one-parameter family meets only those with N = 1, at countably many parameters.
2. **Theorem 2 (PROVED HERE).** One does not need "the limit set *is* an echoing solution". It is sufficient that the limit set *contains* one from which all exits lead out of the class. Consequence: only **minimal** limit sets must be classified, not chaotic or chain-recurrent ones. For solution 1 this holds for each single datum, given the claimed fate of its two exits.
3. **Theorem 3 (finite regularity; content mostly in earlier project files).** For φ in the C^{1,β} closure of smooth functions, 0 < β < β₀, complete null infinity is generic. β₀ > 0 is universal, not explicit, and at most ½ in the present proof. **The method does not reach φ in C², f = rφ_v in C¹.** For every β < 1 the same statement is equivalent to one lower bound for the blueshift along the past cone. That bound mentions no growing mode, no limit set, and no exterior.
4. **The soft argument is REFUTED.** "The change of the singular time is the leading disturbance" is not in conflict with Christodoulou's theorem or with Theorem 3. The exact missing factor is h^{e−k} (Section 4).

**Implication:** for smooth data the open part is (Min) "the minimal parts of each limit set are finitely many echoing solutions with a growing mode, without cycles", and (R2\*\*) "generic data keep a regular center in the limit and avoid the plateau state". For φ in C^{1,β} only the lower bound for the blueshift is open.
**Verdict: good for the reduction (the link on limit sets is weaker than before; (R2\*\*) is unchanged), neutral for the smooth conjecture (not proved), and the finite-regularity theorem exists with a small unspecified exponent only.**

**Literature, stated first.** For the exact self-similar rough family, instability in C^{0,β}, β < k²/(1−k²), is Li, arXiv:2508.07655, Theorems 1.1 and 1.2. Theorem 3 for a *whole class* of smooth data was not found in the texts opened. It was proved in this campaign before this run ([GA] Theorem 3, reviewed; [TR] Theorem A). Theorem 2 is the Butler–McGehee lemma with an acyclic covering (population dynamics), applied to this flow. Theorem 1 is a standard type of stable-set statement. **No claim of novelty.**

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed; project inputs named), **CITED** (text opened, identifier), **[file]** (project statement, not derived again; "reviewed" = one AI referee), **NUMERICAL**, **OUTLINE**, **HEURISTIC**, **OPEN**, **REFUTED**. Script: `scalar_wcc/check.py`.
[RS] ROUND_SMOOTH, [EE] EXIT_ECHO, [RE] REVIEW_EXIT, [GA] GROWTH_A, [RGA] its review, [GB] GROWTH_B, [TR] TRANSFER_2P1, [Syn] SYNTHESIS, [QP] QUASI_PERIODIC, [R1], [R2], [R2S] R2_STAR, [TT] TOPOLOGICAL_TOOLS, [RT] its review, [D] DOMINATION, [RD] its review, [WG] WHY_GROWTH, [ZT] papers/ZENODO_THRESHOLD.

---

## 0. Notation

- Ric = 2dφ⊗dφ, regular center. Data f = rφ_v on an outgoing cone with r = v/2; h = ∂_r(rφ). **Y** = smooth f, C^∞ convergence on compact sets plus the norm ‖f′‖₁+‖f/v‖₁+‖f‖₂. Y is a Fréchet space, so Baire's theorem applies.
- V(f) = first singular label, O its point, C its past cone, t = −log r_C, a = μ/(1−μ), μ = 2m/r, γ(t) = ∫₀^ta_C, b = t−γ, M(t) = max_{s≤t}b(s).
- **P_R** = data with V ≤ R and ∂_vr > 0 on all cones before O. P = ∪P_R. "Enclosed" = there is a sphere with ∂_vr ≤ 0 before O.
- State = h on [0,X] in the variable x = r/(u_\*−u), T = −log(u_\*−u), X^j = C^j([0,X]) modulo constants. u_\* = singular time.
- **Echoing orbit** 𝔅: as in [EE] 2.1, mean blueshift κ < 1, interior rays reach the center before O. N = real dimension of the physical growing modes. The change of u_\* (E_tr, rate 1) and the phase ∂_T𝔅 are not counted. *Hyperbolic* = no physical mode with |z| = 1.
- **𝒮** = compact invariant sets of smooth eternal states with regular centers, uniform gap, no flat member, untrapped exteriors, remaining lifetime 1 ([QP]).

---

## 1. The chain

| no. | statement | status |
|---|---|---|
| 1.1 | Incomplete null infinity ⇒ f ∈ P | [RS] Theorem 1, not reviewed. Input: Dafermos gr-qc/0403032 (opened in [RS], not by me). Hypotheses: his extension principle away from the center holds for this field; his slice is spacelike, ours is a cone, and this routine change is not written |
| 1.2 | P_R is closed in Y. So it suffices that each P_R has empty interior. "Residual" is enough; no open dense set is needed | [Syn] Lemma 2, Theorem A; direct check in [RGA] 5.2 (reviewed) |
| 1.3 | If int P_R ≠ ∅, then **(I)** an open set 𝒪′ of data has smoothly precompact rescaled orbits that tend to one compact set in 𝒮, or **(II)** on an open set generic data lose smooth compactness | [RS] Theorem 5, not reviewed; its input [GB] Lemma 4 and Proposition 1 reviewed |
| 1.4 | (II) means: **(α′)** rescalings converge to the state a = 1, θ = ±1, ζ = ∓1, or **(β)** a limit has a center that is singular at an earlier time | [R2S] Theorem B, [R2]; not reviewed |
| 1.5 | (II) does not occur on an open set = **(R2\*\*)** | **OPEN** |
| 1.6 | In case (I) each limit set that *contains* a terminal echoing orbit *is* that orbit | **PROVED HERE**, Theorem 2 |
| 1.7 | In case (I) each limit set has only hyperbolic echoing orbits as minimal sets, finitely many, without cycles = **(Min)** | **OPEN** |
| 1.8 | N ≥ 1 for these orbits | solution 1: claimed, computer-assisted, not refereed (2.4). Others: NUMERICAL. Unknown ones: **OPEN** (part of (Min) below) |
| 1.9 | Data that converge to an echoing orbit with N ≥ 1 are meagre | [EE] Theorem 5, reviewed ([RE] 12); Theorem 1 here gives the codimension |

> **Theorem 0 [PROVED HERE, given the files in the table].** *(Min), N ≥ 1 for the orbits in (Min), and (R2\*\*) imply: smooth data with complete future null infinity are residual in Y.*
> *Proof.* Suppose int P_R ≠ ∅. By (R2\*\*) case (II) fails, so (I) gives an open nonempty 𝒪′ with precompact orbits and limit sets in 𝒮. By Theorem 2 (ii) each limit set is one echoing orbit with N ≥ 1. By 1.9 these data are meagre. This contradicts Baire's theorem. So each P_R is closed with empty interior. Use 1.1. ∎

**What the chain does not use:** a cone field, domination, an increasing scalar, an entropy bound, or a Lyapunov function. Those are the alternatives for limit sets that violate (Min) (Section 2.5).

---

## 2. Limit sets

### 2.1 Codimension: statement
Data of class (ii) in the task (limit set with two or more growing modes) are meagre by 1.9 already. The following adds the codimension.

Let n ≥ 1, and let 𝓝_n be the set of f ∈ Y whose rescaled interior converges to some smooth echoing 𝔅 with N(𝔅) ≥ n, in the sense of [EE] 5.1. 𝔅 may depend on f.

> **Theorem 1 [PROVED HERE; inputs [EE] Lemma 6.1, Theorems 3, 4, all reviewed, with (2.5) in the form of [RE] 5.2].**
> *(i) 𝓝_n ⊂ ∪_mA_m, a countable union. Each A_m is closed in Y, and there are an n-dimensional space 𝒲_m of smooth functions, an integer k, and L_m, d_m > 0 with this property: if f, f+w+g ∈ A_m, w ∈ 𝒲_m, and ‖w‖_{C^k}+‖g‖_{C^k} ≤ d_m, then*
>  (2.1) ‖w‖ ≤ L_m‖g‖_{C^k}.
> *So A_m is locally a Lipschitz graph over a subset of a complement of 𝒲_m, and it is nowhere dense.*
> *(ii) Let d < n and let 𝓕_d = C¹([0,1]^d;Y) be the space of d-parameter families. The families that meet 𝓝_n form a meagre and shy set in 𝓕_d.*
> *(iii) The families in 𝓕_n for which {p : F(p) ∈ 𝓝_n} is uncountable form a shy set.*

"Shy" is used in the sense of Hunt, Sauer, and Yorke (Haar null in a complete metrizable linear space) [standard, not opened].

### 2.2 Proof of Theorem 1
1. *Pieces.* Fix 𝔅 with N ≥ n, k−2 > κ/(1−κ), k ≥ 3, a small ε = ε(𝔅,k), a rational central time q, and an integer j. Let A be the set of f, regular up to q, that have a u_\* ∈ [q+1/j,j] with the state about u_\* in the closed tube 𝒯_ε(𝔅) for all u ∈ [q,u_\*). By [EE] 6.2 steps 2, 4, 5: A is closed in an open set; u_\* is unique and continuous on A; countably many such A cover 𝓝_n. (Lindelöf's theorem is applied to the subset of 𝔅 with N ≥ n.)
2. *Directions.* Let E_u = ℝE_tr⊕E_ph be the span of all modes with |z| > 1, dim E_ph = N ≥ n, P_u its projection at the matching phase. It annihilates ∂_T𝔅. Fix h₀ ∈ A and independent Y₁, …, Y_n ∈ E_ph at the phase of h₀ at time q. By [EE] Lemma 6.1 there are smooth W_i whose normalized linearized states at q about h₀ are within ε of Y_i in X^{k−1}. 𝒲 = span(W_i).
3. *Difference of two states.* Let f, f′ = f+w+g ∈ A near h₀, w = Σw_iW_i, and s = (u_\*′−u_\*)/(u_\*−q). The states at time q, each about its own u_\*, differ by
 (2.2) D = Σw_iY_i+ℓ(g)+s·x∂_x𝔅+ℛ, ‖ℛ‖_{k−1} ≤ (Cε+o(1))(|w|+|s|+‖g‖_{C^k}), ‖ℓ(g)‖_{k−1} ≤ C‖g‖_{C^k}.
 Here o(1) → 0 when f, f′ → h₀. The map from data in C^k to the state in C^{k−1} is differentiable, and its derivative on C^{k−1} is continuous in the base point; one derivative is lost, which k supplies. The dilation term is x∂_x of a state in the C^k tube, so its error is O(ε)|s| in C^{k−1}. s is small because u_\* is continuous on A.
4. *Stable-set inequality.* Both orbits stay in 𝒯_ε for all T. So |P_uD| ≤ L₀(ε+‖D‖_{k−1})‖D‖_{k−1} ([EE] (2.5), repaired). Since x∂_x𝔅 = E_tr−∂_T𝔅, P_uD = Σw_iY_i+sE_tr+P_uℓ(g)+P_uℛ. The Y_i and E_tr are independent. So
 c(|w|+|s|) ≤ C‖g‖+(Cε+o(1))(|w|+|s|+‖g‖).
 c depends on 𝔅 and on the choice of the Y_i, which can be made uniform over the compact set of phases. Take ε small first, then a small neighborhood of h₀. This is (2.1).
5. *Countable cover.* Y is separable. Cover A by countably many closed balls in which 4 holds, inside the open set of step 1. The intersections with A are the A_m. They are closed in Y. By (2.1) with g = 0, a line parallel to 𝒲_m meets A_m locally at most once. So A_m has empty interior. This is (i).
6. *Families.* Fix m and F ∈ 𝓕_d. For w ∈ 𝒲_m the constant family w is in 𝓕_d. Let (p,w), (p′,w′) satisfy F(p)+w ∈ A_m, F(p′)+w′ ∈ A_m, with p−p′ and w−w′ small. By (2.1) with g = F(p′)−F(p): |w−w′| ≤ L|p−p′|. So w is locally a Lipschitz function of p on a subset of ℝ^d. Divide [0,1]^d and 𝒲_m into countably many small boxes. The set of w for which F+w meets A_m is a countable union of Lipschitz images of subsets of ℝ^d in 𝒲_m ≅ ℝⁿ. For d < n it has measure zero.
7. {F : F([0,1]^d)∩A_m ≠ ∅} is closed, since [0,1]^d is compact and A_m is closed. By 6 its complement contains F+w for almost every w. So it is nowhere dense, and 𝒲_m is a probe that shows that it is shy. Take the union over m. This is (ii).
8. For d = n the area formula for the Lipschitz functions p ↦ w(p) gives ∫#{p in one box : F(p)+w ∈ A_m, w in one box}dw < ∞. So for almost every w this number is finite. "At least i parameters in the box" is a countable union of closed conditions (pairwise separated closed subboxes), so the sets are Borel. Take countable unions. This is (iii). ∎

*Why no theorem on invariant manifolds is quoted.* Bates–Lu–Zeng and Chen–Hale–Tan need a C¹ semiflow on one space. Here the flow loses one derivative, because the rays depend on the state ([RT] 2.3, [EE] 2.4 (a)). The inequality (2.5) is the substitute: it is a two-norm cone estimate in which the essential rate κ−j(1−κ) < 0 (law L5 in C^j) plays the role of the gap. It gives a Lipschitz condition on the set of data and not a manifold. This is sufficient here. The two theorems were not opened by me.

**Consequences.**
- *Solution 2 and higher:* N = 3, 5, 7, 9 [NUMERICAL]. Given these numbers, generic one- and two-parameter families contain no datum that converges to them. This is a rigorous form of "threshold data end at solution 1".
- *Limits.* Theorem 1 concerns convergence to **one** echoing orbit. It says nothing on other limit sets and nothing on an open set of untrapped data.
- *Check* (`check.py`, NUMERICAL, finite dimension): in a nonlinear map with N expanding directions, one-parameter families come arbitrarily close to the stable set for N = 1, and not for N = 2, 3.

### 2.3 What (B) needs: the limit set must only *contain* a good orbit
> **Lemma 1 (Butler–McGehee) [standard; proof here for a semiflow].** *Let an orbit x(T) be precompact, and let M ⊂ ω(x), M ≠ ω(x), be compact, invariant, and isolated: some closed neighborhood 𝒱 contains no full orbit of ω(x) that is not in M. Then ω(x) contains a full orbit z with z(0) ∉ M and α(z) ⊂ M.*
> *Proof.* x(T_n) → M for some T_n → ∞. x leaves 𝒱 after each T_n, since otherwise ω(x) ⊂ 𝒱 and ω(x) = M. Let T_n+τ_n be the first exit. τ_n → ∞, because M is invariant and the flow is uniformly continuous on finite times on the closure of the orbit. A subsequence of x(T_n+τ_n+·) converges to a full orbit z ⊂ ω(x), z(0) ∈ ∂𝒱, z(T) ∈ 𝒱 for T ≤ 0. Its α-limit set is invariant and in 𝒱, so it is in M. ∎

*CITED for comparison:* Yang–Ruan, Differential Integral Equations 9 (1996), Theorem 3.3 and Corollary 3.4 (text opened): the same for compact isolated invariant sets of flows on locally compact spaces. They say that Hale–Waltman (1989) treat asymptotically smooth semigroups; that paper was not opened. Here compactness of the orbit replaces these hypotheses.

*Isolation.* A hyperbolic echoing orbit γ is the only compact invariant set in a small C^k tube ([QP] Proposition 4). So it is isolated. α(z) = γ, since γ has no proper invariant subset.

**Definitions.** For echoing orbits in S ∈ 𝒮 write γ ⇝ γ′ if some full orbit z ⊂ S, z ∉ γ, has α(z) = γ and γ′ ⊂ ω(z). γ is **terminal** if no z ∉ γ with α(z) = γ has its closure in a member of 𝒮.

> **(Min)** *For each S ∈ 𝒮 that is the limit set of a datum: (M1) each minimal set in S is a hyperbolic echoing orbit with N ≥ 1, and S contains only finitely many of them; (M2) the relation ⇝ inside S has no cycle. γ ⇝ γ counts as a cycle.*

The list may depend on S. So an infinite sequence of echoing solutions with κ → 1, as the solutions (n,n) suggest, is permitted.

> **Theorem 2 [PROVED HERE; inputs Lemma 1, [QP] Proposition 4, [GB] Lemma 5 as corrected in [RT], [RS] Theorem 3].** *Let f ∈ P be smooth, with smoothly precompact rescaled orbit and uniform gap.*
> *(i) If ω(f) contains a terminal hyperbolic echoing orbit γ, then ω(f) = γ.*
> *(ii) Under (Min), ω(f) is one echoing orbit γ.*
> *In both cases the orbit converges to γ up to phase and constant. So for N(γ) ≥ n, f lies in the set of Theorem 1.*
>
> *Proof.* ω(f) is in 𝒮: lifetimes are 1 by [GB] Lemma 5; a flat member would make O regular; exteriors are untrapped by [RS] Theorem 3, since the lag is bounded. (i) If ω(f) ≠ γ, Lemma 1 gives z ∈ ω(f), z ∉ γ, α(z) = γ. Its closure is in ω(f) ∈ 𝒮. This contradicts "terminal". (ii) ω(f) contains a minimal set, so some γ_{i₁}. If ω(f) ≠ γ_{i₁}, take z as above. ω(z) ⊂ ω(f) contains a minimal set γ_{i₂}. So γ_{i₁} ⇝ γ_{i₂} ⊂ ω(f). Also ω(f) ≠ γ_{i₂}, because γ_{i₁} ⊂ ω(f) and the two orbits are equal or disjoint; if they are equal there is a cycle already. Repeat. An infinite sequence in a finite set contains a cycle, against (M2). So ω(f) is one orbit. ∎

**Comparison with Theorem R of [QP].** Its hypothesis (P1′) asks that *every chain transitive set* consists of echoing orbits and connections. (M1) asks this of *minimal* sets only. A horseshoe or a heteroclinic tangle that contains periodic orbits is now treated by (M2) and finiteness, without a description of its other orbits. What (M1) must still exclude: a quasi-periodic torus, other nonperiodic minimal sets, and infinitely many periodic orbits. (M2) is formally stronger than (P2′), since γ ⇝ γ′ needs only γ′ ⊂ ω(z) and not ω(z) = γ′.

**No Lyapunov function is needed.** The earlier negative results on strict functionals ([TT] 2.3) concern the whole flow. Lemma 1 uses compactness only.

### 2.4 Solution 1
- *Inputs.* Existence: Reiterer–Trubowitz, arXiv:1203.3766 (abstract, as quoted in [RS]; "we do not study perturbations"). One growing mode: Gonçalves, Zenodo 25547669, main theorem as quoted in [ZT]: the space of physical Floquet modes with positive rate is one-dimensional, rate in [2.674040, 2.674115]. *Comparison with the use:* it concerns Floquet modes that are analytic across the light cone, and by its own remark no evolution statement. [EE] Lemma 2.1 identifies modes in C^j with smooth ones; that a smooth mode is analytic is claimed in the other works and not here. Kuang (physics-commons issue 8444) states the count in C^k, k ≥ 2, and the two fates. All of these are computer-assisted and not refereed.
- *Exits.* N = 1 gives two exits, normalized to their own singular time. One disperses: it has infinite lifetime, so it is not in a member of 𝒮. The other collapses. Its rescaled states tend to the self-similar state K = 1/3 (numerical orbit in [RD] 6), whose exterior is trapped. So its closure is not in a member of 𝒮 either.

> **Corollary 1 [CONDITIONAL on N = 1 and the two fates].** *Solution 1 is terminal. If solution 1 lies in the limit set of a smooth f ∈ P with precompact orbit, the orbit of f converges to it, and f lies in a closed set of codimension one in the sense of (2.1), n = 1.*

- This holds for **each single datum**, with no genericity. [R1] Theorem 4 had it for an attractor of an open set. In particular solution 1 cannot be one stage of a recurrent compact history.
- *It needs precompactness.* Without it, f can pass solution 1 again and again and form its singularity later. Then a limit is solution 1 about a wrong singular time. This is scenario (β) of 1.4.
- *So for data in case (I) statement (B) of the task can be weakened to:* **(B\*)** "the limit set of generic data in an open subset of P contains solution 1, or another terminal orbit with N ≥ 1". (B\*) excludes case (I), since these data would be meagre. By [QP] Section 4, 58 of 61 computed threshold evolutions come close to solution 1 [NUMERICAL]. Those data are threshold data and not data in an open subset of P, so they do not test (B\*) directly.

### 2.5 If (Min) fails
For a member S of 𝒮 that is not covered by (Min) the reviewed criteria remain: Theorem A of [TT], Theorem 1 of [D], and the criterion [WG] Theorem 1 (not reviewed). Each makes the data with limit set in S meagre from a property of the perturbations of S. So WCC follows also from (R2\*\*) and: "generic data in case (I) have a limit set that satisfies (Min) or one of these criteria". By [RD] 6 a set with a connection that leaves along the fastest direction violates the cone hypothesis. Theorem 2 treats exactly such connections, if they end outside 𝒮. So the two methods complement each other.

---

## 3. Finite regularity

### 3.1 The scaling
Let a perturbation act at the time t on C, where the scale is r_C = e^{−t}. It must have relative width and relative amplitude of order one there. On the data cone its width and its amplitude in f are
> h = e^{−b(t)}, amplitude e^{−γ(t)}.

- *Without the blueshift* (data given on the cone at time t): amplitude η, width r. Then ‖·‖_{C^k} ~ ηr^{−k}. f and h are dimensionless, so there is no helping power of r. This tends to 0 for no k ≥ 0. Scale invariance alone gives nothing, and the naive version of the argument fails for k = 0 already.
- *With the blueshift:* ‖·‖_{C^k} ~ e^{−γ+kb} = h^{γ/b−k}. It tends to 0 if and only if k < γ/b. For an echoing or self-similar cone this is
> (3.1) **k < e := κ/(1−κ).**

| solution [NUMERICAL except the first] | κ | e | f = rφ_v: largest integer k | φ |
|---|---|---|---|---|
| self-similar K = 1/3 (trapped) | 1/3 | 1/2 | 0 | C^{1,β}, β < ½ |
| solution 1 | 0.386 | 0.629 | 0 | C^{1,β}, β < 0.629 |
| solution 2 | 0.661 | 1.950 | 1 | C² |
| solution 3 | 0.768 | 3.31 | 3 | C⁴ |
| solution 4 | 0.825 | 4.71 | 4 | C⁵ |
| solution 5 | 0.859 | 6.09 | 6 | C⁷ |

Above e, exterior changes of this size make no trapped sphere in a fixed collar of C ([TR] Theorem B, not reviewed). So (3.1) is a border and not only a limit of the proof.

### 3.2 The theorem
𝒴_β = data in the absolutely continuous space X that are locally in the closure of smooth functions in C^{0,β}, with the joint topology. So φ is in C^{1,β}.

> **Theorem 3.** *(a) (each datum) [PROVED HERE from [TR] Theorem A, not reviewed]. Let f ∈ P be smooth, and let n > 0 with*
>  (3.2) sup_t[γ(t)−nM(t)−(4n+½)log(2+t)] = ∞.
> *For each j+β < n, f is a limit in C^{j,β} and in X of smooth data with a trapped sphere before the first singular label, so with complete null infinity.*
> *(b) (universal exponent) [GA Theorems 2, 3; reviewed]. There is a universal β₀ > 0 such that (3.2) holds for every smooth f ∈ P and every n < β₀. So for 0 < β < β₀ the data with complete future null infinity are residual in 𝒴_β. β₀ = m₀/(1−m₀) ≤ ½.*
> *(c) (reduction) [PROVED HERE, given [TR] Theorem A]. Let j+β ∈ (0,∞) and let 𝒴 be the closure class of this order. If P_R∩𝒴 has interior, it contains a nonempty open set of smooth data (in the topology of 𝒴 on smooth data) on which*
>  (3.3) γ(t) ≤ nM(t)+(4n+½)log(2+t)+C for all t and each n > j+β, so liminf_{t→∞}γ(t)/t ≤ (j+β)/(1+j+β).

*Proof.* (a) By [TR] Theorem A each f_λ = f+λ(v−V)₊ⁿχ, λ ≠ 0, has trapped spheres that accumulate at O. (v−V)₊ⁿχ is in the closure of smooth functions in C^{j,β} for j+β < n, and in X. Mollify f_λ. Trapping on a compact regular region is an open condition in X, so the mollified datum has a trapped sphere. Let λ → 0. Complete null infinity: 1.1. (b) is quoted. Its proof: γ ≥ (m−o(1))t and M ≤ (1−m+o(1))t for each m < m₀, which is (3.2) for n < m/(1−m). Then (a), P_R closed, and density of smooth data. (c) A ball of 𝒴 in P_R contains smooth data, and these form an open set. If (3.2) held for one of them with some n > j+β, (a) would give data in the ball outside P_R. So (3.2) fails for all such n, which is the first part of (3.3). M(t) → ∞, since otherwise γ stays below C log t while b = t−γ is bounded, which is impossible. At a time s where b reaches a new maximum, M(s) = s−γ(s), so (1+n)γ(s) ≤ ns+O(log s). Such times are unbounded. Let n → j+β. ∎

**Remarks.**
1. *Use of "smooth".* Christodoulou's Theorem 3.1 (math/9901147, text opened) needs "γ unbounded" and limsup h(s)/g(s) = ∞ with g = e^{−γ/4}, s = e^{−t−5γ}. His data are in BV∩L¹ (Theorem 4.1). For a general BV datum γ can grow slowly, and no Hölder order is available. Li says the same of his Theorem 1.3: "we cannot expect the perturbations can be made small in a more regular norm than BV". For smooth f the linear growth of γ gives the order.
2. *Sign and position.* The perturbation vanishes for v < V. It has one sign here. Christodoulou's f₁ has a jump at C; f₂ and the function in (a) are continuous. In (a) both signs of λ are permitted.
3. *Genericity.* (a) alone is density. With "P_R is closed" it gives a residual set in the complete space 𝒴_β. In the smooth space Y it gives nothing, because the topology of Y is finer.
4. *Codimension.* For each smooth f ∈ P the whole line f+λ(v−V)₊ⁿχ, λ ≠ 0, n < β₀, leaves P. So within 𝒴_β there is an explicit direction that depends on f through V only.
5. *Full Hölder spaces are different.* Smooth functions are not dense there. Zheng, arXiv:2605.16235 (abstract opened), claims stability of rough self-similar solutions in a localized Hölder topology. The project disputes one step (SZ_CONFLICT). There is no conflict with Theorem 3 in either case.

### 3.3 The open statement in finite regularity
> **(K_β) [OPEN for β ≥ β₀].** *Each nonempty set of smooth data that is open in the topology of 𝒴_β and contained in one P_R contains a datum for which (3.2) holds with some n > β.* *Sufficient: a datum with liminf γ/t > β/(1+β).*

> **Corollary 2 [PROVED HERE, given 1.1, 1.2, [TR] Theorem A].** *For β > 0 the following are equivalent: (K_β) holds; each P_R∩𝒴_β has empty interior. Both imply that complete null infinity is generic for φ ∈ C^{1,β} (closure of smooth functions).* *Proof.* If P_R∩𝒴_β has interior, (3.3) contradicts (K_β). If all interiors are empty, no such nonempty open set exists: smooth data are dense in a ball of 𝒴_β and P_R is closed, so P_R would contain the ball. ∎

- **This replaces both (Min) and (R2\*\*) by one inequality on the background.** It contains no perturbation, no compactness, and no exterior.
- *How far could it reach?* If every untrapped smooth collapse had mean blueshift at least 0.386, the value of solution 1, the statement would hold for all β < 0.629. Solution 1 stops it there. In this range solution 1 needs **no** growing mode.
- *How large a part of the smooth problem is this?* None directly. For φ ∈ C², that is k = 1 for f, solution 1 satisfies (3.3), and a growing mode is necessary in the argument.
- *First failing line for an explicit β₀:* the proof that quiet phases have bounded length uses compactness ([GA] Theorem 1). I tried to replace it by an identity of Morawetz type on the interior of C. Such an identity must fail near the static solution φ = ct, which has a persistent core with 2m/r ≈ ½, unless the flux at the edge of the core is used. Also, a small core of size ρ costs only mass ρ on C but contributes order one to each scale-invariant integral. So no identity with a boundary term on C alone can work [HEURISTIC]. **No explicit β₀ is proved.**
- *Conjecture (not used):* m₀ = 1/3, so β₀ = ½. Reason: the essential growth rate of the linear flow in H¹ for h is (3κ−1)/2 (law L5 with one derivative more: it is negative exactly for κ < 1/3), K = 1/3 is the border case, and no smooth example with κ < 1/3 is known. A solution can have rate 0 above a negative essential rate, so this is no proof [HEURISTIC].

---

## 4. Is there a soft argument from rough instability to smooth instability? REFUTED

*The proposed argument.* Let E_tr (change of the singular time) be the leading disturbance of an untrapped limit set. Then an open set of smooth data is naked. Christodoulou: trapped data are BV-close to each of them. Trapped data are open in BV, and smooth data approximate them. So smooth trapped data accumulate at each naked datum.

| step | correct? |
|---|---|
| E_tr leading at one echoing orbit (N = 0, hyperbolic) ⇒ an open C^k set converges to it, k > e+2 | yes, [EE] Addendum, reviewed. Here "untrapped nearby" is an extra condition ([EE] 7.4 (N)) |
| trapped **smooth** data accumulate at each such datum | yes, in BV, in AC, and in C^{j,β}, j+β < n as in Theorem 3 (a) |
| they accumulate in C^k for the k of the open set | **no: this line fails** |

*Exact missing factor.* The trapped data of Theorem 3 (a) contain a part of width h and size at least e^{−γ} ~ h^e. Its C^k norm is ≥ c·h^{e−k}, and h → 0. So the C^k distance tends to infinity for k > e. If an open C^k ball is contained in P_R, then k ≥ e for each echoing limit in it, by (3.3). **So the two facts never meet: rough instability acts at orders below e, and an open smooth set exists only at orders k ≥ e.** A mollification at a fixed scale does not help: the C^k size is fixed by the width that the trapping mechanism needs.

*Controls.*
- K = 1/3 has both properties at once: κ = 1/3 and E_tr leading, an open set of smooth data converges to it ([GA] Theorem 5, reviewed), and rough changes of order below ½ are amplified at its cone ([TR] 5.2). It is trapped, so it is no counterexample to WCC. It shows that the two properties are compatible.
- The stable untrapped solution of the SU(2) sigma model is smooth and attracts an open set. But it has κ = 0 on C (AMPLITUDE 6.2, project proof), so the rough mechanism is absent there. It shows only that "untrapped" and "E_tr leading" are compatible in another model. **No example with all three properties is known.**

*Answer to question 3 of the task.* No soft argument of this type excludes an untrapped limit set without a dominating physical direction. The only consequence of rough instability for such a set is (3.3).

---

## 5. The smallest open set for the smooth statement

| | statement | weakest useful form | evidence |
|---|---|---|---|
| O1 | (Min): the minimal sets in each limit set are finitely many hyperbolic echoing orbits with N ≥ 1, no cycles | (B\*): in each open subset of P generic data in case (I) have a terminal orbit with N ≥ 1 in the limit set | [QP]: no quasi-periodic set found; solutions 1 to 3 in no cycle along the leading direction; N = 1, 3, 5, 7, 9 [NUMERICAL] |
| O2 | (R2\*\*): on no open subset of P do generic data show (α′) or (β) | – | none seen in 15,120 data (NAKED_SEARCH) [NUMERICAL] |

- O1 and O2 together are not weaker than needed for this route, but they are **not equivalent** to WCC: (Min) speaks of every limit set, also of those that no open set of data approaches.
- As a pure logical statement the open part is one sentence: *no P_R has interior.* It implies O2. It does not imply O1.
- *Which one is weaker today?* O2 has no method: one needs a lower bound for the response of late states to changes of the data ([R2S] 4.4). O1 has one for connections (Theorem 2) and none for nonperiodic minimal sets.
- *Finiteness in (Min)* is asked inside one limit set only, which is compact with a uniform gap. By [QP] Proposition 5, infinitely many echoing orbits in one compact set would accumulate at a set that is not a hyperbolic echoing orbit.

---

## 6. Verdict on the weaker topologies

| class of f = rφ_v | status of generic complete null infinity | source |
|---|---|---|
| BV∩L¹ | theorem: each exceptional datum lies on a 2-plane of good data | Christodoulou 1999, Theorem 4.1 [CITED, opened] |
| absolutely continuous | preprint: codimension one | An–Tan, arXiv:2402.16250v2, Theorem 1.1 [CITED, statement opened]; the data there are ϑ = r∂_vφ with ∫|ϑ′|+∫|ϑ|/v finite |
| closure of C^∞ in C^{0,β}, 0 < β < β₀ (φ ∈ C^{1,β}) | **proved in this project** (one AI referee; last step uses 1.1, not reviewed). Residual set | Theorem 3 (b) |
| the same, β₀ ≤ β < 1 | open; follows from (K_β) | 3.3 |
| f ∈ C^k, k ≥ 1 | open; exterior method excluded at solution 1 | 3.1 |
| C^∞ | open; O1 and O2 | 5 |
| one self-similar rough background | instability below the threshold order | Li, arXiv:2508.07655, Theorems 1.1, 1.2 [CITED, opened] |

**So: yes, a finite-regularity version is proved in the project, for an unspecified small β₀. No, it is not a C^k statement with k ≥ 1 for f, and it gives no information on C^∞.** Before a public claim a human expert must read [GA] Theorems 1, 2 and [TR] Theorem A. The unpublished paper by seven authors on a blueshift criterion ([TR] 2.5) can overlap with it.

*Comparison with the texts named in the task.*
- Li, Theorem 1.1: k²∈(0,1/3), interior perturbations of the self-similar solution, small in C^{p/(1−p)}, p < k². This is (3.1) with κ = k². It is for one background. Theorem 1.3: general singular data, interior perturbations small in BV.
- Liu–Li, arXiv:1710.02922 (introduction opened): a second proof of Christodoulou's theorem, data α₀ = ∂_r(rφ) ∈ BV.
- Li–Li, arXiv:2609.15107, and An–Wu, arXiv:2609.04723 (abstracts opened): non-spherical perturbations of self-similar backgrounds, below the threshold or in a critical norm.
- Zheng, arXiv:2605.16235 (abstract, parts of the introduction): "The validity of the Weak Cosmic Censorship conjecture … for initial data with derivatives in C^{0,k²/(1−k²)}∩BV remains open at this time."
- *None of these contains a genericity statement for a class C^{0,β} or C^k in 3+1 dimensions.* "An–Zhang" and Singh's paper were not opened in this run; for Singh, 2402.00062, only the quotation in FINITE_SMOOTHNESS was used.

---

## 7. Next steps, in order
1. Second reader for Theorem 1 (step 3) and Theorem 2.
2. (K_β) for one β < 0.629, for example through a proof that an untrapped smooth collapse has mean blueshift above 1/3. This would give φ ∈ C^{1,1/2} and needs no mode.
3. (M1): exclude a nonperiodic minimal set that carries a two-dimensional leading bundle; [QP] 5.3 states the planar case.
4. Fates of the exits of solutions 2 and 3 along the slower directions, to test (M2).

## 8. Weak points, and search record

**Check first.**
1. *Theorem 1, step 3:* the dependence of the state at time q on the data, with one derivative lost, uniformly near h₀; and that ε is chosen before h₀ and W_i.
2. *Theorem 1, step 8:* the Borel property and the area formula on a subset (extend the Lipschitz function).
3. *Theorem 2:* closure of ω(f) in 𝒮. It uses [RS] Theorem 3 (no review) and the lifetime lemma of [GB].
4. *Corollary 1:* the collapsing exit is known to tend to K = 1/3 by one computation, in which three boundary values were compared.
5. *Theorem 3 (a), (c)* rest on [TR] Theorem A. It has no referee report of its own; [RGA] 5.4 derived the same comparison in outline.
6. *Theorem 0* rests on several project theorems without a second reader (table in Section 1).
7. *Scope:* spherical symmetry only. Theorem 2 and the family statement in Theorem 1 are abstract and can transfer; Theorem 3 uses the round trapping criterion.

**Refuted or abandoned in this run.** (1) The soft argument, Section 4. (2) An interior identity of Morawetz type with boundary terms on C only: for quadratic densities in (θ, ζ, a) the two-term combinations have no sign already in flat space (hand computation, not stored). (3) The pointwise inequality "d/dt log‖h_y‖² ≤ 3a_C−1": a collapsing inner core violates it [HEURISTIC].

**Search** (2027-01-01). arXiv interface, three queries sorted by date (weak cosmic censorship with scalar; naked singularities with scalar field; smooth, cosmic censorship, spherically symmetric): newest titles read to 2026-12-20, nothing on C^k or smooth genericity in 3+1. Four web searches: regularity threshold; Butler–McGehee lemma; codimension and prevalence of families; Hale–Waltman. INSPIRE, Zenodo, GitHub, MathSciNet were not queried in this run; [RS] 1.4 and [RGA] 8 record earlier queries.
*Opened in this run (parts):* math/9901147 (Theorems 2.1, \*, 3.1, 4.1), 2508.07655 (Theorems 1.1 to 1.3, Remarks 1.4 to 1.7), 1710.02922 (introduction), 2402.16250v2 (Theorem 1.1), 2609.15107, 2609.04723 (abstracts), 2605.16235 (abstract, parts), Yang–Ruan 1996 (Sections 1 to 4). Downloaded copies were deleted.
*Closest text to the family statement:* Smania, arXiv:1508.07388 (search summary only here; compared in REVIEW_TOPOLOGICAL_TOOLS 8).
*Not opened:* Christodoulou 1991, 1993, 1994; Dafermos gr-qc/0403032; 1203.3766; Zenodo 25547669 (used through [ZT]); Hale–Waltman; Butler–Waltman; Hunt–Sauer–Yorke; Bates–Lu–Zeng; Chen–Hale–Tan; An–Zhang; Singh.

**Project files read.** In full: ROUND_SMOOTH, OPEN_PROBLEM, R1, R2, R2_STAR, ESTABLISHED_2, TOPOLOGICAL_TOOLS, DOMINATION and their reviews, QUASI_PERIODIC, NAKED_SEARCH, FINITE_SMOOTHNESS, GROWTH_A, REVIEW_GROWTH_A, GROWTH_B, SYNTHESIS, EXIT_ECHO, TRANSFER_2P1. In large part: WHY_GROWTH, REVIEW_EXIT, ZENODO_THRESHOLD. No existing file was changed. No git command was run.

**Files:** `scalar_wcc/check.py`, `check.log` (run inside with `../.venv/bin/python check.py`, a few seconds).

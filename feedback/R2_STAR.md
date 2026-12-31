# (R2\*) in the round model: the plateau scenario is one explicit state; the cascade scenario stays open (2026-12-31)

One author (AI), one session, no second reader. Scripts, logs: `r2_star/checks.py`, `checks.log`, `plateau.py`, `plateau.log`.
Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center, 3+1.
Levels: **PROVED** (argument here, not refereed, from the named inputs); **[PROJ f]**, **[REV f]** (project file f, without / with a referee report); **CITED**; **SYMBOLIC**; **NUMERICAL**; **FORMAL**; **CONDITIONAL**; **OPEN**; **REFUTED**.
[R2], [RS] = ROUND_SMOOTH, [GB] = GROWTH_B, [EE] = EXIT_ECHO, [NL] = NOLIMIT, [ND] = NODUST, [Dr] = DRIFT, [Syn] = SYNTHESIS, [R1], [OE] = ONE_EXIT, [Lad] = LADDER.

**Link to WCC/SCC.** Weak censorship for generic smooth data needs compactness of rescalings at an end that no trapped surface encloses. (R2\*) is this statement in the round model. Section 6 states what the vacuum proof must supply. No statement here concerns strong censorship directly.

**One line: (R2\*) is not proved. The plateau scenario is reduced to convergence to one explicit state. The cascade scenario is not excluded by counting tunings. That argument is false as logic.**

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | [GB] Proposition 1 **holds after repair**: (K2) must be read locally uniformly in time; three small additions | Section 1 |
| 0.2 | **Lemma 1.** A second exact identity, the mirror image of [R2] Theorem 1: it compares two outgoing cones instead of two ingoing rays | PROVED; SYMBOLIC; checked on an exact solution |
| 0.3 | **Theorem A (excess bound).** On each outgoing cone before O, for all spheres r₁ < r₂ with v ≤ V: ∫(a−1)d log r ≤ log(1+log(r₂/r₁))+C\*, C\* universal | PROVED |
| 0.4 | So a plateau at level μ₀ > ½ has length at most L(μ₀). At μ₀ = ½ no bound L exists. **½ is the exact border** | PROVED |
| 0.5 | Christodoulou's 1991 criterion cannot see a plateau of any length: it is a condition on one thin annulus | PROVED (3.1) |
| 0.6 | **Theorem B.** The plateau scenario occurs if and only if some rescaling of f converges to the state a = 1, θ = ±1, ζ = ∓1 for all times | PROVED |
| 0.7 | "Infinitely many near-threshold stages form a set with empty interior": | **REFUTED** as an argument (4.2) |
| 0.8 | **Theorem C.** At an interior point of P_R in scenario (β), the distance of the state to trapped states is at least c·e^{−Ct} | PROVED |
| 0.9 | **Proposition D.** If stages come closer and closer to a trapping threshold on an open set, the first-order response of the threshold coordinate tends to 0, or its second-order response is unbounded | PROVED (elementary) |
| 0.10 | (R2\*) is equivalent to (R2\*\*) in Section 5 | PROVED, given [R2] and [GB] Prop. 1 |

**Plain meaning.** There were two ways to lose control at the center. In the first way, the ratio of mass to radius stays at one half or more over many scales. We proved that it can stay only at exactly one half, and that the solution then looks like one known explicit solution. In the second way, the collapse almost forms a smaller singularity again and again. It was hoped that this needs infinitely many coincidences. That reasoning is wrong: a typical orbit of many simple systems does this.
**Implication:** the first way is now a question about one explicit solution. The second way needs a new idea on how changes of the data propagate. **Verdict: good for the first scenario, bad for the proposed proof of the second, neutral for the conjecture.**

---

## 1. Referee report on [GB] Proposition 1

Statement: (K1) bounded lag, (K2) limits extend smoothly to r = 0 at every time, (K3) rays of limits come from C. Then the orbit is precompact in C^m([0,X]) for each m.

| step | verdict | reason or repair |
|---|---|---|
| 1, collar | holds | [Dr] Theorems 1, 2 with one c and m c ≥ A+3. The collar width depends on m. This is harmless |
| 2, r ≥ ηr_C | holds | Backward rays satisfy σ(−s) ≥ σ−s, so they stay in a compact range. (K3) and compactness of Ω give one time τ(η). The equation for ∂_σ^mθ is linear in it, with lower orders as source. *Addition:* ζ_C is bounded only in L² on unit windows. This is sufficient for Gronwall |
| 3, uniform δ(z) on a unit window | **repair** | Smoothness of each cone at the center does not give one δ for a time interval. Forward in time it does: ∫θ² is bounded per unit of log r and m ≤ Cr, so inner boundary terms vanish as r → 0. Backward from a time t₀ I have no proof. **Read (K2) as: the limit extends as a smooth spacetime with a center line.** Then δ is locally uniform in time. All uses in [R2] and [RS] can be read in this way |
| 3, selection of a core | holds | This is [EE] Theorem 1 for sequences. Its displacement is at most CKη_n^{1−ε}. Take K_n → ∞ with K_nη_n^{1−ε} → 0 ([REV GA] 2.4 checks the same point) |
| 3, all derivatives at the center | holds | Each late ray at r < δr_C entered at r = δr_C or was present at a fixed time and has reached the center. The weight argument of [EE] 5.2 applies |
| end of the interval, x against r/r_C | **addition** | u_\*−u = ∫r_C dt/ν_C with ν_C = ½exp∫a dσ. The lower bound ν_C ≥ ½ is clear. The upper bound needs a ≤ C(r/r_C) near the center. This is the result of step 3, so the order of the steps matters |

**Verdict: holds after repair. No change for its use in [R2], with (K2) read as above.** In [R2] Proposition 6 (β), "not smooth at r = 0 at some time" must then read "does not extend smoothly to a neighborhood of the center at some time".
- Inputs not checked again: [EE] Theorem 1 [REV], [Dr] Theorems 1, 2 [REV GA 2.2 for Theorem 1].
- *Link:* this proposition is the round form of smooth compactness at an unenclosed end.

---

## 2. Exact statements

Notation of [R2] 1.1: O, V, C, r_C, t = −log r_C, σ = log(r/r_C), a = μ/(1−μ), θ = r∂_rφ, ζ = −r∂_uφ/ν, λ = ∂_vr, ν = −∂_ur, W = exp∫_σ^0(1−a). P_R = smooth data with V ≤ R and ∂_vr > 0 on all cones u < V. Ω̂ = all limits of f rescaled about spheres (u_n,v_n), v_n ≤ V, u_n → O. Ω ⊂ Ω̂ = limits about C.

> **(R2\*).** *There is no nonempty open set of smooth data in P_R in which generic data have a rescaled limit in Ω̂ with a singular center.*

By [R2] Proposition 6 a singular center means (α) or (β).
> **(α), plateau.** *Some z ∈ Ω̂ has an outgoing cone with* (2.1) *E(σ) := ∫_σ^0(a−1)dσ′ ≥ 0 for all σ < 0.*
> **(β), cascade.** *(α) does not occur, and some z ∈ Ω does not extend smoothly to a neighborhood of the center at some time.*

In (β) all derivatives of f are bounded on r ≥ ηr_C at late times, for each η > 0. A loss occurs only at radii o(r_C).

**Which cone?** Three different sets must be kept apart.
1. *The past cone C* (ingoing). On Christodoulou's self-similar examples a is constant on C at every scale. This is not a plateau in the sense of (2.1).
2. *An outgoing cone u < V.* The center of f is regular there, so a → 0 as r → 0. A plateau of f has a finite length and ends at a core radius ρ(u) > 0. "Down to the center" is a property of a limit with ρ/r → 0.
3. *The outgoing cone u = V.* It lies at v > V and is in no element of Ω̂.

So the self-similar examples do not realize (α): for them a ≤ K < 1 on all cones inside C [NUMERICAL, K up to 1−10⁻⁸].

---

## 3. The plateau scenario

### 3.1 The 1991 criterion does not see a plateau
Christodoulou 1999, p. 192: *"there are positive constants c₀ ≤ 1/e and c₁ ≥ 1 such that if δ₀ ≤ c₀ and η₀ > c₁δ₀ log(1/δ₀), then S₂ intersects an apparent horizon before S₁ reduces to a point on Γ"*, with δ₀ = r₂/r₁−1 and η₀ = 2(m₂−m₁)/r₂.
- On a plateau with constant μ₀, η₀ = μ₀δ₀/(1+δ₀) < δ₀ ≤ c₁δ₀log(1/δ₀). **The hypothesis fails on every annulus, for each μ₀ < 1 and each length [PROVED].** For μ₀ = 1 the quotient η₀/(δ₀log(1/δ₀)) is at most 0.731.
- The logarithm belongs to one annulus. It is not a sum over scales. Christodoulou's sum over scales, γ = ∫a_Cdt, amplifies *changes* of the data. It does not trap the solution itself (REVIEW_CORE, Section 3).
- *A true sum over scales exists, but for a−1 and not for a.* This is Theorem A.

### 3.2 The second identity
Let X = λν/r², N = log(ν/r), and
 F′ = 2ζ²+4/(1+a), S′ = 3(1−a)²/(1+a)+(1+a)(ζ+2θ/(1+a))² ≥ 0.

> **Lemma 1 [PROVED; SYMBOLIC].** *Let u₁ < u₂ be two outgoing cones and J(v) = ∫_{u₁}^{u₂}F′(ν/r)du on the ray v, as long as r > 0. Then*
>  (3.1) ∂_v[ J(v)+N(u₁,v)−N(u₂,v) ] = −∫_{u₁}^{u₂}X S′du ≤ 0.

*Proof.* ∂_vN = (a−1)λ/r, and r∂_ua = ν(1+a)(a−ζ²). So N_{uv} = X[(1+a)(a−ζ²)−(1−a)²]. With a_σ = (1+a)(θ²−a), ζ_σ = −aζ−θ, one has ∂_v(F′ν/r) = X[∂_σF′+(a−1)F′]. The difference ∂_v(F′ν/r)−N_{uv} is −XS′ (residual 0). ∎
- It is the image of [R2] (2.1) under u → −v, v → −u, which exchanges θ and ζ. On the flat collapsing universe both sides are −4.3724599314.

**Consequence.** Let v₁ < v₂. Put Q(u) = N(u,v₁)−N(u,v₂) = ∫_{v₁}^{v₂}(1−a)d log r on the cone u, and let T₁ = fall of log r on the *inner* ray between u₁ and u₂. Then
 (3.2) Q(u₂)−Q(u₁)+∫∫X S′ = J(v₁)−J(v₂) ≤ ω(T₁), ω(T) = (4+2A)T+2log(1+A).
Here ∫ζ²dT = ∫a dT−[log(1+a)] ≤ AT+log(1+A) was used, and a ≤ A ([NL] 3.1, universal for v ≤ V).
- *Meaning.* The excess of a over 1 between two rays cannot be lost faster than at a bounded rate in the clock of the inner ray, **for every distance of the rays**. This gives the persistence in time that [R2] 3.2 lacked.

### 3.3 The excess bound
> **Theorem A [PROVED; input [NL] 3.1].** *Let O be a first singular point, u < V a cone, r₁ < r₂ two spheres on it with v ≤ V, ℓ = log(r₂/r₁). Then for each s > 0*
>  (3.3) **∫_{r₁}^{r₂}(a−1)d log r ≤ log(1+ℓ/s)+ω(s).** *With s = 1: ≤ log(1+ℓ)+C\*, C\* = 4+2A+2log(1+A).*

*Proof.* Let G be the left side and v₁ < v₂ the two rays. Use as time τ the fall of log r on the outer ray v₂, τ = 0 on the given cone. T₁(τ) = fall on v₁.
1. dT₁/dτ = (ν/r)(v₁)/(ν/r)(v₂) = e^{Q}, and Q(0) = −G. By (3.2), Q ≤ −G+ω(T₁).
2. The distance of the rays is ℓ−τ+T₁(τ). It is positive as long as r₁ > 0. So T₁ > τ−ℓ, and T₁ reaches s at a time τ₁ < ℓ+s. (T₁ → ∞ when v₁ reaches the center, so T₁ reaches s before this.)
3. On [0,τ₁], T₁ ≤ s. So s = T₁(τ₁) ≤ τ₁e^{−G+ω(s)} < (ℓ+s)e^{−G+ω(s)}. ∎

- *In words.* If a > 1 over many scales, the inner shells fall much more slowly than the outer ones, in log r. The outer shells would reach them. This cannot happen while all rays arrive at a regular center.
- *As a criterion.* If (3.3) is violated on a cone with regular vertex, some ray v ≤ v₂ does not arrive at a regular center. So there is an earlier central singularity, or a sphere with ∂_vr ≤ 0. This accumulates over scales.
- **Answer to "how long can a plateau last".** Let μ ≥ μ₀ on log length ℓ, a₀ = μ₀/(1−μ₀).

| level | bound for ℓ | level of proof |
|---|---|---|
| μ₀ > ½ | (a₀−1)ℓ ≤ log(1+ℓ)+C\*. So ℓ ≤ L(μ₀) = O((C\*+log(1/(a₀−1)))/(a₀−1)) | PROVED |
| μ₀ = ½ | none: the static solutions φ = ct with regular center ([RS] 3.1) are regular, untrapped, and have a → 1 as r → ∞. On them the excess never exceeds 0.185 [NUMERICAL] | PROVED (no bound) |
| μ₀ < ½ | none, by the same example | PROVED |

- *Constants.* The proved A is very large (log A < 36, [NL] 3.1), so L(μ₀) is not a realistic number.
- *Restriction to asymptotically flat data.* Cut the static solution at some r₂ and continue smoothly to zero field. By domain of dependence the triangle v ≤ v₂ does not change. So no bound at μ₀ = ½ can follow from "regular and untrapped triangle" alone.
- *Along solutions with a true first singular point.* The self-similar interiors with K → 1 have {a > ½} of log length 0.84, 1.40, 1.98, 3.13, 4.20 for 1−K = 10⁻², 10⁻³, 10⁻⁴, 10⁻⁶, 10⁻⁸ [NUMERICAL]. This is ¼log(1/(1−K))+const, and ¼ is the inverse of the rate 4 of [R1] Theorem 2. Smooth members exist for a sequence K_n → 1 ([PROJ COUNTING] 1.7). Their exteriors are trapped. So a bound at μ₀ = ½ for unenclosed ends must use the exterior.

### 3.4 The limit is explicit
> **Theorem B [PROVED; inputs Theorem A, [NL] 3.3, 3.4, [ND] Theorem 1].** *Let f be smooth with first singular point O, untrapped for v ≤ V. Then (N) of [R2] fails if and only if Ω̂ contains the state*
>  (3.4) **a ≡ 1, θ ≡ ±1, ζ ≡ ∓1 for all t ∈ ℝ, σ ≤ 0.**

*Proof.* "If": on (3.4) all integrals of 1−a vanish. So (N) fails for spheres of f close to it. "Only if": by [R2] Lemma 0 there is z ∈ Ω̂ with (2.1) on the cone u₀.
1. *Choice of an inner ray.* (3.3) passes to limits. So 0 ≤ E(σ) ≤ log(1+|σ|)+C\*. There are a constant C_z and σ₁ → −∞ with E(s) ≤ E(σ₁)+C_z for all s ∈ [σ₁,0]. (If E is unbounded take the first point where E = n, C_z = 0. If E is bounded take C_z = sup E.)
2. *All rays move.* Let v₁ start at σ₁, and let u₂ be the cone where v₁ has fallen by T₁ = 1. For a ray s ∈ [σ₁,0], (3.2) for the pair (v₁,s) gives N_s−N₁ ≥ −C_z−ω(1). So s falls at least by c_z = e^{−C_z−ω(1)}. It falls at most by |σ₁|+1, so u₂ lies in the domain of z.
3. *Total defect.* (3.2) for the pair (v₁,0), with Q(u₀) = −E(σ₁) ≤ 0 and Theorem A on the cone u₂:
  (3.5) ∫∫X S′du dv ≤ ω(1)+C\*+log(2+|σ₁|).
4. *A good block.* Divide [σ₁,0] into blocks of length m. In one of them the integral is at most Cm(1+log|σ₁|)/|σ₁|. Rescale about its outer end and let σ₁ → −∞. The limit z′ is in Ω̂ (a limit of a limit about spheres with v ≤ V). S′ is convex in (ζ,θ), and a converges uniformly. So S′ = 0 on the set swept by the rays that start in [−m,0], for the time c_z. So a = 1 and ζ = −θ there. Then a_σ = 0 gives θ² = 1, ζ_σ = −ζ−θ = 0 and Dθ = W(θ+ζ) = 0 give a constant sign. W = 1, so the swept set is [−m,0]×[0,c_z]. Let m → ∞.
5. *All times.* Now some z ∈ Ω̂ equals (3.4) on (−∞,0]×[0,T₀], T₀ > 0. On the cone T₀, E ≡ 0, so C_z = 0. Apply steps 2 to 4 at this cone with c = e^{−ω(1)}. Rays are parallel before T₀, so the new limit equals (3.4) on [0,T₀+c]. Repeat. Move the base sphere to the middle of the time interval and let its length tend to infinity. ∎

> **Corollary 1 [PROVED].** *(i) (α) is the statement "some rescaling of f about spheres in v ≤ V converges to (3.4)". (ii) If (3.4) is not in Ω̂, then there is no plateau, and the conclusions of [R2] Theorem 2 hold: uniform blueshift gap, and all rays inside C come from C.*

This removes the first failing line for (α) in [R2] 3.2.

### 3.5 What is known at the state (3.4), and the first failing line
- *It repels in every direction [PROVED, linear].* The flow is e^{t}e^{3tJ}, J = (1+∂_σ)^{−1} ([R1] Theorem 2). On L²(−∞,0], with g = Jf: ⟨Jf,f⟩ = |g|²+½g(0)² ≥ 0. So ‖δθ(t)‖ ≥ e^{t}‖δθ(0)‖ for **every** perturbation. To stay near (3.4) for a time T, the solution must enter with precision e^{−T}.
- *This does not exclude (α).* I tried this argument: "a repeller in all directions is stable backward in time, so a plateau of length m needs a time e^{cm} to form, so it has length ≤ C log t". **It is false.** The explicit solution of [Lad] connects the state with θ = 1 to the state with θ = −1, along a front that crosses all rays. Each front multiplies distances of neighboring rays by 2+√3 (checked: ∫(1−a)dt = 1.316958 = log(2+√3)). So a plateau can grow geometrically by changes of sign. The echoing solutions of high number do this [NUMERICAL, Lad].
- **Question of the task: is a plateau down to the center compatible with a regular center at each earlier time and smooth data?** For f itself no, at each fixed time. For a sequence of finite plateaus with lengths tending to infinity: not excluded, and no example is known. It would be an orbit that visits echoing solutions of higher and higher number, or static cores φ = ct of smaller and smaller size.
- **First failing line for (α):** *generic smooth data in an open subset of P_R do not come arbitrarily close to (3.4).* All arguments above use only v ≤ V. The static example and K_n → 1 show that such arguments cannot be sufficient uniformly. The missing input is a statement on the exterior v > V, or on generic data.
- *Implication:* scenario (α) is a question about one explicit, linearly solvable state. **Verdict: good.**

---

## 4. The cascade scenario

### 4.1 Definition of a stage
Let z ∈ Ω be as in (β), and let X_f(t_n) → z. At a time 0 the center of z is singular. f is regular there. So f passes, near t_n, close to data with an earlier singular label, and does not form the singularity. The closeness ε_n tends to 0 along the sequence. **ε_n → 0 is required along one sequence only, at any rate, with any waiting times.**

### 4.2 The counting argument fails
*Proposed:* each stage needs one tuning, so data with n stages lie in a set that shrinks geometrically in a transversal direction, and infinitely many stages give empty interior.

What is true:
> **[EE] Theorem 5, [OE] Theorem 1 with m = 0 [REV].** *Data whose rescaled orbit stays from some time on in a small tube around one echoing solution with N ≥ 1 are meagre.*

A cascade leaves the tube and returns. Then the argument fails, for two separate reasons.

**Reason 1: the number of histories grows** [PROVED, standard example]. D(x) = 2x mod 1, fixed point 0. A stage = a visit to the interval (0,1/i). For each prescribed list of visiting times the set is contained in 2^{−n}-small intervals. But {x : for each i there is n with D^n x ∈ (0,1/i)} is a countable intersection of open dense sets. **So the generic point performs infinitely many stages, closer and closer to the threshold.** The solenoid of [R1] 4.1 has this map as a factor and attracts an open set.

**Reason 2: contraction between stages** [PROVED, elementary]. Let the return map of the threshold coordinate be x ↦ Cx^{s}, x > 0, s = (contraction rate)/(expansion rate) of the saddle. For s > 1 every small x > 0 tends to 0. **So an open set of data performs infinitely many stages with x_n → 0, and every nearby datum does the same.** This is the attracting cycle of connecting orbits. For s < 1 it does not occur.

So "the exit theorem at each stage, uniformly" gives nothing without two more statements:
> **(U), definite loss.** *There is δ > 0 such that each curve of states that crosses a stage with size of order one contains a part of relative length ≥ δ with trapped spheres before the end V.*
> **(G), growth.** *Each open set of data contains a curve whose image at some stage has size of order one across the threshold.*

(U) and (G) together exclude cascades on open sets: the open set then contains trapped data [PROVED, immediate]. (U) at one stage is sufficient.
- *(U):* for the first echoing solution it follows from the claimed fates of its two sides (dispersal, trapped surface) [CONDITIONAL on unrefereed computer-assisted papers, see R1 4.2]. For the unknown singular limit z it is OPEN: the other side of the threshold could contain earlier untrapped singular points.
- *(G):* **this is the first failing line.** It is not a statement on one stage. The passage expands, but between two stages the difference can contract by any factor. An open set of data converging to K = 1/3 shows that total contraction is possible for smooth data ([REV GA] Theorem 5).

### 4.3 What can be proved: the depth of stage n
> **Theorem C [PROVED; inputs [R2] Theorem 2, [GB] Prop. 1 steps 1, 2].** *Let f be interior to P_R, with a C^k ball of radius d₀ in P_R, and let (N) hold. Fix η > 0. Let 𝓝(t) be the infimum of ‖g−X_f(t)‖_{C^k} over cone states g that differ from X_f(t) only on a compact part of −|log η| < σ < 0 and whose development has a trapped sphere in v ≤ V. Then 𝓝(t) ≥ c·e^{−Ct} for late t, C = C(f,k,η).*

*Proof.*
1. Let g be such a state at time t, at distance ε. Keep f on the ingoing ray v₀ that is at σ = log η. Solve the characteristic problem backward in u, for v₀ ≤ v ≤ V, down to the first cone. All rays here have r > 0, and at earlier times they stay in σ ≥ −L′, since by (N) they come from C.
2. There all derivatives of f in σ of order ≤ k+1 are bounded. a and ζ are determined on each cone by integration outward from v₀. So the difference satisfies, in C^k(σ), an inequality with rate C(1+|ζ_C|), as long as it is ≤ 1. ∫|ζ_C| ≤ Ct. So it is at most εe^{Ct}. The change of the coordinate from σ at time t to σ at time 0 is contained in C.
3. If ε ≤ c e^{−Ct} with small c, the solution exists down to the first cone. It gives smooth data g₀, equal to f for v ≤ v₀ and near V, with ‖g₀−f‖_{C^k} < d₀. Its development has a trapped sphere. This contradicts g₀ ∈ P_R. ∎

- *Meaning.* In (β) near a trapping threshold the closeness ε_n is not smaller than a power of r_C. With the threshold law ρ/r_C ~ ε^{1/λ} the core radius satisfies log(r_C/ρ_n) ≤ C(1+t_n) [FORMAL].
- *Not a contradiction.* (β) needs only ε_n → 0. In Reason 1 almost every orbit has ε_n of order 1/n, far above e^{−Cn}.
- It is the analog of γ ≤ kM+C log t ([Syn] Theorem C) for changes inside the cone.

### 4.4 A cascade on an open set forgets first-order changes
> **Proposition D [PROVED].** *Let B be a ball of radius d₀ around f in a Banach space of data, 𝒜_n: B → (−∞,0) of class C², |𝒜_n″| ≤ M_n. Then |𝒜_n′(f)w| ≤ max(√(2M_n|𝒜_n(f)|), 2|𝒜_n(f)|/d₀)·‖w‖.*

*Proof.* Let ‖w‖ = 1 and 𝒜_n′(f)w ≥ 0. For 0 < p < d₀: 0 > 𝒜_n(f+pw) ≥ −|𝒜_n(f)|+p𝒜_n′(f)w−½M_np². Take p = min(d₀,√(2|𝒜_n(f)|/M_n)). ∎

*Use.* Let 𝒜_n be the coordinate across the threshold at stage n: 𝒜_n < 0 means "passes", 𝒜_n = 0 means "leaves P_R". On an open set in P_R it has no zero. If 𝒜_n(f) → 0 and M_n is bounded, then **every smooth change of the data has a response that tends to 0 at the stages.**
> **(M), memory [OPEN].** *Each open set of cascading data contains f and a smooth w with limsup_n |𝒜_n′(f)w|²/(M_n|𝒜_n(f)|) = ∞.*

(M) excludes cascades across a trapping threshold on open sets [PROVED from Proposition D, under its assumptions, which include the existence of 𝒜_n and (U)]. (M) needs no growth faster than an entropy. A response that does not decay is sufficient if M_n is bounded.
- *Difference from (R1).* [GB] Theorem 1 needs a growing direction that dominates and is faster than the entropy. Here the threshold is one-sided, so a non-decaying response is sufficient.
- *Heuristic in favor of (M)* [FORMAL]. Near the first echoing solution the passage multiplies differences by ε^{−1} at the scale of the core. The effect on the scale r_C has the additional factor ρ/r_C ~ ε^{1/λ}. With λ = 2.674 the net factor is ε^{−0.63} → ∞. So passages expand. No bound is known for the contraction in the waiting times.

**Is (β) generic or rare?** Not decided. Rare if there is memory, (M). An open set is possible, as far as present arguments show, if differences decay between stages. **Verdict: bad for the proposed proof; the failing line is now exact.**

---

## 5. Conclusion for the round model

> **(R2\*\*) [OPEN].** *There is no nonempty open set of smooth data in P_R in which generic data f have one of:*
> *(α′) a sequence of spheres in v ≤ V, tending to O, about which the rescaled solutions converge to a = 1, θ = ±1, ζ = ∓1;*
> *(β) no such sequence, but a rescaled limit about C whose center is singular at some time.*

**(R2\*) ⇔ (R2\*\*)** by Theorem B and [R2] Proposition 6 [PROVED, given these files].

**What the smooth spherically symmetric conjecture rests on** (sufficient, by [RS] Theorem 7 and [R2] Theorem 7′):

| statement | content | status |
|---|---|---|
| (R1) | no compact finite-dimensional attractor of smooth, untrapped, eternal solutions | OPEN; one self-similar orbit: proved |
| (R2\*\*) (α′) | generic data do not approach one explicit repelling state | OPEN; needs the exterior or genericity |
| (R2\*\*) (β) | generic data do not approach data with an earlier central singularity | OPEN; sufficient for trapping thresholds: (U) and (M) |

It also rests on the inputs of those files, among them the 1991 and 1993 theorems of Christodoulou, the preprint 2612.33501 through [Syn] Theorem C, and files with one author. (R1) and (β) have the same difficulty: no lower bound is known for the response of late states to smooth changes of the data. (β) is "an attractor that touches the boundary of the regular states".

---

## 6. Vacuum form of each step

| step here | why it works in the round model | vacuum form and first missing step |
|---|---|---|
| a ≤ A, weak compactness | regular center, no trapped sphere, monotone mass | "unenclosed implies a bound of the shear flux on each annulus". **No analog. This is the named first missing step** |
| Lemma 1 (two outgoing cones) | log(ν/r) solves a scalar equation. A completed square exists | Compare log\|tr χ̲\| on two ingoing cones. The equation contains \|χ̂\|², \|χ̲̂\|², χ̂·χ̲̂, torsion, and an angular divergence. First missing step: a square that controls the mixed and torsion terms, after integration over spheres |
| Theorem A (excess bound) | ingoing rays do not cross, and one number compares their clocks | "Unenclosed implies: the ingoing expansion cannot exceed the border value over many scales." First missing step: Lemma 1, then a replacement for non-crossing, since generators can focus in some directions |
| Theorem B (explicit limit) | S′ = 0 has two solutions, up to sign one state | Classify vacuum states with zero defect. First missing step: the defect itself. The static round state has matter, so it has no direct vacuum analog |
| Theorem C (depth of a stage) | the backward characteristic problem has r > 0 and no loss of derivatives | An interior change at stage j pulled back to the data costs at most e^{Ct}. First missing step: smooth bounds away from the center (C_σ), and the constraints (the loss is finite per stage, [OE] 2.4) |
| failure of the counting argument; Proposition D | logic, no equation | **Transfers unchanged.** A vacuum proof cannot exclude repeated near-threshold stages by counting growing modes at each stage |

**What a vacuum compactness proof must supply.** (1) A universal flux bound from "no trapped surface". (2) An inequality that accumulates over scales with a sharp border, as in Theorem A. In the round model it reduces one of the two losses to one explicit solution. (3) A lower bound for the response of late states to changes of the data. In the round model (1) and (2) hold, and (3) is still missing. So compactness estimates alone will not be sufficient.

---

## 7. Three places where an error is most likely

| place | risk | check |
|---|---|---|
| Sign and clock in Lemma 1 and (3.2) | With the other sign Theorem A would bound the wrong quantity | Symbolic residual 0. The integrated identity agrees to 1e−8 on an exact time-dependent solution, and Q(u₂)−Q(u₁) = 1.34 ≤ J(v₁) = 11.96 there. Static solutions: excess ≤ 0.185, consistent with (3.3), with a up to 1.19 |
| Theorem B, steps 2 to 4 | Rays in the good block could be almost frozen (W → 0), and then S′ small would say nothing | This is why σ₁ is a near maximum of E. Step 2 bounds the fall of each ray from below. Inside a block of fixed length W is bounded on both sides, since 0 ≤ a ≤ A. Test: a state with mean of a above 1 would be frozen, and Theorem A excludes it |
| "Persistent plateau" and Section 3.5 | The linear repelling property suggests a stronger theorem (length ≤ C log t) | Tested against the explicit transition solution: the stronger claim is false and is not used. Theorem B uses no linearization |

*Other weak points.* (1) Theorem C, step 2, is written briefly; it uses standard characteristic estimates. (2) In Proposition D the coordinate 𝒜_n is assumed. It is constructed only near a hyperbolic echoing solution. (3) An error of mine that the script removed: I first expected long plateaus in self-similar interiors at moderate K. A wrong start value in the first run seemed to confirm this. The corrected run gives lengths below 1 for K ≤ 0.99. (4) [R2] Lemma 0, Proposition 6, and Theorem 2 are used; I checked only Lemma 0 line by line, and it holds.

## 8. Sources
- Christodoulou, Ann. of Math. 149 (1999), math/9901147, text read in `papers/` (introduction, Section 2 to (2.13)). Trapping criterion: 3.1. Extension criterion as he states it: *"if the ratio of mass to radius of spheres tends to zero as we approach a point at the center of symmetry from its causal past, then the solution extends as a regular solution to include a full neighborhood of the point."* The mass ratio on C enters his proof only through γ: *"we shall assume in the following that the function γ is unbounded"*. He states no lower bound of μ on C.
- Christodoulou, Ann. of Math. 140 (1994), introduction read: solutions with regular data that *"develop singularities that are not preceded by a trapped region but have future light cones expanding to infinity"*.
- An–Chen–Singh, [2610.20468](https://arxiv.org/abs/2610.20468), preprint, summary of the abstract only: C¹ extension if sup μ < 3/8 and the blueshift exponent is bounded, by higher-order Morawetz-type identities. The border ½ in Theorem A concerns a mean over scales and is a different statement. I did not compare the identities with Lemma 1.
- An–Chen–He, [2612.33501](https://arxiv.org/abs/2612.33501), preprint, summary of the abstract only: a uniform lower bound of 1−2m/r near the center, a blow-up at the mass scale, and a rigidity step.
- The model examples in 4.2 are standard [memory].
- *Search:* two web queries. Theorem A, Lemma 1, and Theorem B were not found. This is a weak search. **No claim of novelty.**

## 9. Files read
In full: ESTABLISHED, R2, GROWTH_B. In large part: ROUND_SMOOTH, R1, NOLIMIT, EXIT_ECHO, LIMITS, DRIFT, ONE_EXIT. In part: REVIEW_ONE_EXIT, LADDER, GROWTH_A, REVIEW_GROWTH_A, SYNTHESIS, NODUST, RATE_ONE, CRITICAL_REG, REVIEW_CORE. By search only: COUNTING, UNIFORM, LYAPUNOV.
No existing file was changed. No git command was run.

**One line: does not close. (R2\*) is equivalent to (R2\*\*): generic data avoid one explicit state (α′) and avoid data with an earlier central singularity (β). First failing lines: a statement on the exterior for (α′), and a lower bound for the response of late states to smooth changes of the data for (β).**

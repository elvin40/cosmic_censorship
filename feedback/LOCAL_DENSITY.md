# The local part of weak censorship through density alone (2026-12-30)

One author (AI), no second reader. Script and log: `local_density/check_semicontinuous.py`, `.log`.
Labels: **PROVED** (argument written here, from the named theorems); **CONDITIONAL** (on a named statement); **HEURISTIC**; **CITED**; **OPEN**.
[Red] = FULL_WCC_REDUCTION.md, [Nos] = NOSYM_INSTABILITY.md, [Eps] = EPS_REGULARITY.md. X, (X1) to (X3), Λ_R, Λ, u*, 𝓘(x), W(u₁), T_c, TIP, and "outer trapped enclosure" are defined in [Red] 1 to 3.

## 0. Results

| no. | statement | level |
|---|---|---|
| 0.1 | **Trapping at bounded depth is impossible (Theorem 1).** Let x_k → x, and let Ω_k be outer trapped enclosures of x_k. The Ω_k leave every compact part of the visible region of x. So a small perturbation traps only after amplification over a number of scales that tends to infinity | PROVED |
| 0.2 | **"Concentration at all scales plus a small perturbation at a deep scale gives a trapped surface" is false as a general principle.** The size, measured in units of the scale, must be at least a fixed δ_*, unless the background is almost marginal at that scale | PROVED under bounded rescaled geometry (1.2) |
| 0.3 | **Gluing cannot be smoothly small (Proposition 2.1).** A trapped surface inside a regular ball of radius ρ ≤ 1 costs a universal C³×C² distance. If the change has support in the ball, it costs at least cρ^{−j} in C^j×C^{j−1}, j ≥ 3 | PROVED |
| 0.4 | **A strict increase of the loss time is not sufficient, not even at infinite rate (Proposition 3.4).** There is an abstract counterexample | PROVED |
| 0.5 | **Theorem 3 (earlier is as good as later).** If censorship is not generic, then there is an open set of bad data with a dense subset of data y at which Λ_R has a *quadratic lower support*: Λ_R(y+z) ≥ Λ_R(y)+⟨ζ,z⟩−σ\|z\|². So censorship follows if, at each bad datum, small opposite perturbations make the *average* time of loss earlier by more than any multiple of (size)² | PROVED (Hilbert class). First-order version: any complete metric class, also C^∞ |
| 0.6 | Theorem 3 does not use S1, S2, S3, or S4, a trapped surface, or a blueshift on the past cone. It needs one instability with rate λ > ς/2 (3.6) and the sign "earlier on average" | the implication is PROVED; the instability is OPEN |
| 0.7 | First unproved line: statement (E) in Section 5 | OPEN |

**What this does not do.** It proves no case of censorship. It replaces the target "trap the singular point" by a weaker target. The existence of an instability for every bad vacuum datum remains open, as in [Red] 6.4.

---

## 1. Idea 1: small in C^k, large at a small scale

### 1.1 Theorem 1 [PROVED]
**Setting.** x ∈ X, u₁ < u*(x). For large c let K_c = J⁻(T_c∩{u ≤ u₁})∩J⁺(H). It is compact. Let the outgoing cones {u = const} have positive expansion near T_c. (In the Bondi region the expansion is 2/r+O(r⁻²).) Let u₀ be an early retarded time, in the exterior region of (X3).

**Theorem 1.** (i) Let Ω be an outer trapped enclosure of x with J⁺(Ω)∩T_c∩{u ≤ u₀} = ∅. Then Ω∩J⁻(T_c∩{u < u₁}) = ∅.
(ii) The same holds for all data x′ in a neighborhood of x, with T_c, u₀, u₁, and K_c transferred by the diffeomorphism of (X2).

*Proof.* (i) Suppose not. Then A = J⁺(Ω)∩T_c∩{u ≤ u₁} is compact and contains a point with u < u₁. Let q ∈ A be a point of minimal u. So u₀ < u(q) < u₁.
1. q ∈ ∂J⁺(Ω), since points of the interior have neighbors with smaller u on T_c. Also q ∉ Ω for c large, or one moves c a little. So q lies on a null geodesic η ⊂ ∂J⁺(Ω) from S = ∂Ω, orthogonal and outgoing, without focal point before q. By Raychaudhuri θ < 0 along η before q.
2. η is tangent at q to the generator of C = {u = u(q)}. Otherwise J⁺(η) contains points of T_c near q with smaller u. So η and C share a null segment that ends at q. Take q′ on it, a little before q. The null hypersurface 𝒩 from S along η is smooth at q′.
3. Near q′, 𝒩 lies in {u ≥ u(q)}. Otherwise a point of 𝒩 ⊂ J⁺(Ω) with smaller u can be followed along its outgoing cone to T_c. This gives a point of A with smaller u.
4. So 𝒩 touches C at q′ from the side u ≥ u(q), the inner side. Two null hypersurfaces that touch in this way have ordered expansions: θ_𝒩(q′) ≥ θ_C(q′) > 0. This contradicts step 1.

(ii) The proof uses only the metric on K_c, positivity of θ_C near T_c, and the exterior region. These are open conditions in C³ on a compact set. The number θ < 0 on S needs no uniform bound. ∎

**Corollary 1.1 [PROVED].** Let P be a visible TIP of x, x_k → x, and Ω_k outer trapped enclosures of x_k as in (i). For each compact Y ⊂ P, Ω_k∩Y = ∅ for large k. *(Each point of P lies in J⁻(T_c∩{u < u₁}) for some c and u₁ < u*(x).)*

**Meaning.** S3 of [Red] cannot be proved by a perturbation that acts at one fixed scale, however deep. In [Red] S3, the enclosures move to the end of P as k → ∞.

### 1.2 The number of scales that is necessary
**(BG)** Let Y₀ ⊂ Y₁ ⊂ … be compact and exhaust P, Y_n = the part up to scale s_n = 2^{−n}. Let a difference of solutions, measured in C^m in units of s_n, satisfy δ_{n+1} ≤ e^{Λ₀}δ_n while δ_n ≤ δ_*. Let Theorem 1 (ii) hold at scale s_n when δ_n ≤ δ_*, with δ_* independent of n.
This holds, for example, for a background whose rescaled geometry is bounded in C^{m+2} and whose outgoing cones have a uniform margin θ ≥ c/s_n. A discretely self-similar cone with 2m/r < 1 on it is of this type.

**Proposition 1.2 [PROVED from (BG)].** A datum with an outer trapped enclosure that meets Y_n has distance at least c·s_n^{Λ₀/log 2} from x. *Proof.* If δ₀ < e^{−Λ₀n}δ_*, then δ_j ≤ δ_* for all j ≤ n. ∎

**Answer to the question of the task.** A perturbation at a deep scale must have relative size ≥ δ_* there. A perturbation placed on the slice t_n with relative size δ_* is not small on H, unless the backward evolution makes it small. That is the same as growth in the forward direction. So:
- *Concentration is not a source of trapping.* It can supply a growth rate. The rate, and not the concentration, decides.
- *What [Eps] supplies.* Theorem 1 of [Eps] gives s^{1/2}‖R‖_{L²} ≥ ε₀ at every scale. High-frequency waves with energy → 0 satisfy this too ([Eps] 5.4). So it gives no upper bound on the missing energy in 1.3, no direction, and no sign.

### 1.3 The missing energy, and the marginal exception
On a section of the past cone N, the energy that is missing is h = (2/β₀)e^{−t−B}A ([Nos] (3.3)), with A = −¼Jθ_Lθ_k. In units of the scale it is of order e^{−B}A in *every* direction ϑ.
- *Sign.* Only A matters. The background concentration must lower the outgoing expansion. Large curvature does not do this by itself.
- *Isotropy.* The infimum over ϑ is necessary in the An–Luk form. The anisotropic form (Klainerman–Luk–Rodnianski; An 2401.02003) replaces the round section by a graph over it. Then the energy in a small angular disc is sufficient, but it must be larger on that disc. It is never o(1) in units of the scale, by Theorem 1.
- *Exterior pulses.* A pulse of width δ and amplitude δ^m needs δ^{1+2m} ≥ e^{−(1+κ)t} and δ^{1+m} ≤ e^{−t}. So m < κ/(1−κ) ([Nos] 7.2; assertion in the script). For a pulse of size O(w^k) in the metric with k large this fails at every scale.
- *Regular point:* κ = 0, no m > 0. This is the stability of Minkowski space.

**Proposition 1.3 (marginal exception) [CONDITIONAL on polynomial bounds for the forward and backward evolution on [0,t_n], and on Lemma E at scale s_n with uniform constants].** If sections S_n of N satisfy sup_{S_n}A⁺ ≤ ε_n with ε_n s_n^{−M} → 0 for every M, then there are x_k → x in C^∞ with trapped surfaces near the end of P. *Sketch.* Use a smooth ingoing pulse of width s_n and relative amplitude Cε_n^{1/2} just before S_n. It lowers Jθ_L by ε_n in all directions. The polynomial bounds give smallness on H. ∎
So the exact extra condition is: *the background approaches marginality faster than each power of the scale.* No self-similar naked example has this property, since there A ≥ c.

---

## 2. Idea 2: gluing

### 2.1 Proposition 2.1 (lower bound) [PROVED]
There are universal ε₀, c > 0. Let (g,k) be smooth data, and let B_ρ be a coordinate ball with ρ ≤ 1 in which the rescaled data g_ρ(y) = g(ρy), k_ρ(y) = ρk(ρy) satisfy ‖g_ρ−δ‖_{C³(B₁)}+‖k_ρ‖_{C²(B₁)} ≤ ε₀. Let (g′,k′) be vacuum data with an outer trapped enclosure in D⁺(B_{ρ/2}). Then
 (2.1) ‖g′−g‖_{C³(B_ρ)}+‖k′−k‖_{C²(B_ρ)} ≥ ε₀.
If g′−g and k′−k are supported in B_ρ, then for each j ≥ 3
 (2.2) ‖∂^j(g′−g)‖_∞+‖∂^{j−1}(k′−k)‖_∞ ≥ c_j ρ^{−j}.
*Proof.* Suppose the rescaled difference is ≤ ε₀. Then (g′_ρ,k′_ρ) is 2ε₀-close to flat data in C³×C². Its development on D⁺(B_{0.9}) is C²-close to Minkowski space. In Minkowski space let T = {t+r = 0.9} and u = t−r. For p ∈ D⁺(B_{1/2}) the minimum of u on J⁺(p)∩T is u(p) ≤ ½, and there r ≥ 0.2. So the minimum in the proof of Theorem 1 is attained away from the axis, where the cones have expansion ≥ c. The proof of Theorem 1 applies, and there is no trapped enclosure. So the rescaled difference is ≥ ε₀. Now ∂^i(g′_ρ−g_ρ) = ρ^i∂^i(g′−g) and ∂^i(k′_ρ−k_ρ) = ρ^{1+i}∂^i(k′−k), and ρ ≤ 1. This is (2.1). For compact support, integrate from the boundary: sup|∂^i f| ≤ Cρ^{j−i}sup|∂^j f|. This is (2.2). ∎
- The bound does not become small with ρ. A tiny black hole is far away in C³, and farther in higher norms as ρ → 0. It is near only in norms below scaling, such as the energy norm.
- *Sharper published form.* Luk–Moschidis (2204.09855): no trapped surface in the initial hypersurface if the data are near those of a spacelike hypersurface of Minkowski space in the critical Besov norm B^{3/2}_{2,1}.
- *Consequence for gluing theorems.* Corvino–Schoen, Carlotto–Schoen, and obstruction-free gluing solve the constraints. They do not change this bound. Li–Yu (1207.3164) and Shen–Wan (2506.16117) insert configurations that are large at their own scale, as (2.1) requires.

### 2.2 Gluing on a late slice
Glue at scale s on the slice t* − s, with relative size of order 1, and evolve back to H.
- *Without growth.* The change disperses backward: metric amplitude s and width s at distance 1. So its C^j norm on H is about s^{1−j}. It tends to 0 only for j < 1. The critical norm is preserved.
- *With a gain s^{κ′} from the background:* j < 1+κ′. The class is rough again, as for exterior pulses. **HEURISTIC** (linear dispersion).
- *Smooth closeness* thus needs that the change has frequency O(1) on H and is of order 1 at scale s. This is exactly a growing direction of the interior.

**Verdict for ideas 1 and 2.** At bounded rescaled geometry both reduce to the same object: a perturbation of the *interior* that grows in units of the scale. No construction by hand at a small scale can replace it.

---

## 3. Idea 3: the time of loss as a semicontinuous function

### 3.1 The exact criterion in [Red]
Theorem A and Corollary 2.2: for x in the set F of bad continuity points, δ may depend on x but not on k. At a point of continuity a finite Λ admits no such δ. So **a definite gain at arbitrarily small distance is the whole content.** A gain that tends to 0 gives nothing directly.

### 3.2 A first-order criterion in each complete metric class [PROVED]
Let d be a complete metric for X. Λ_R is lower semicontinuous ([Red] Lemma 2.1).

**Theorem 2.** Let censorship not be generic, so Λ_R ≤ n on an open set 𝒪 ≠ ∅ ([Red] Theorem A). Let the closed ball B̄(x₀,ρ) ⊂ 𝒪. Then there is y with d(y,x₀) ≤ ρ/2 and
 (3.1) Λ_R(x′) ≥ Λ_R(y) − (2n/ρ)·d(x′,y) for all x′ ∈ B̄(x₀,ρ).
*Proof.* Ekeland's variational principle for the lower semicontinuous function Λ_R ≥ 0 on the complete space B̄(x₀,ρ), with Λ_R(x₀) ≤ inf+n and distance parameter ρ/2. ∎

**Corollary 3.1 [PROVED].** Censorship is generic if there are arbitrarily large R such that each x with Λ_R(x) < ∞ has a sequence x_k → x with
 (3.2) (Λ_R(x) − Λ_R(x_k))/d(x_k,x) → ∞.
So one may show that small perturbations lose null infinity **earlier**, at infinite rate. The gain may tend to 0.
It is even sufficient that, in each open set of bad data, (3.2) holds on some nonempty open subset. The reason is that the points y in (3.1) are dense in 𝒪.

*Why "earlier" is the natural direction.* Λ_R is lower semicontinuous, so limits can only have a smaller value. A minimization is stable under limits. For "later" one needs the upper envelope Λ_R^*(x) = limsup_{x′→x}Λ_R(x′). The same proof with −Λ_R^* gives: censorship is generic if at each x with Λ_R^*(x) < ∞ some x_k → x satisfy (Λ_R(x_k) − Λ_R^*(x))/d(x_k,x) → ∞. At discontinuity points this requires uniform gains at all nearby data.

### 3.3 A second-order criterion in Hilbert classes [PROVED]
Let X be (an open part of) a Hilbert manifold with (X1) to (X3). *Example:* asymptotically flat vacuum data of high finite Sobolev order. Bartnik (gr-qc/0402070) proves that the vacuum data form a Hilbert submanifold of the phase space at his regularity. For higher order I use the same statement as an assumption; the same type of argument (surjectivity of the linearized constraints) should give it. (X3) needs enough decay. The word "generic" then refers to this Sobolev class.

**Theorem 3.** Let censorship not be generic in X, and let 𝒪 and R be as in 3.2. Then for a dense set of y ∈ 𝒪, in a smooth chart ψ with ψ(y) = 0, there are ζ and σ ≥ 0 with
 (3.3) Λ_R(x′) ≥ Λ_R(y) + ⟨ζ,ψ(x′)⟩ − σ|ψ(x′)|² for x′ near y.
*Proof.* Borwein–Preiss (Trans. AMS 303 (1987), Theorem 3.1; quoted in this form by Clarke–Stern–Wolenski 1993): the proximal subdifferential of a lower semicontinuous function on a Hilbert space is nonempty on a dense subset of its domain. Apply it in the chart to Λ_R∘ψ^{−1}, finite on ψ(𝒪), with value +∞ outside a closed ball. ∎

**Corollary 3.2 (averages) [PROVED].** Let y be as in (3.3). Let x_1,…,x_N be data near y with weights p_i, Σp_i = 1, |ψ(x_i)| ≤ ε, |Σp_iψ(x_i)| ≤ Cε². Then
 (3.4) Σp_iΛ_R(x_i) − Λ_R(y) ≥ −C′ε², C′ = C|ζ|+σ.
In particular, for each C² curve γ in X with γ(0) = y:
 (3.5) Λ_R(γ(ε))+Λ_R(γ(−ε))−2Λ_R(y) ≥ −C′ε².

**Corollary 3.3 (criterion) [PROVED].** Censorship is generic in X if for arbitrarily large R, each datum x with Λ_R(x) < ∞ lies on a C² curve γ with
 (3.6) liminf_{ε→0} ε^{−2}[Λ_R(γ(ε))+Λ_R(γ(−ε))−2Λ_R(x)] = −∞.
Again, a nonempty open part of each bad open set is sufficient. The curve is available for each solution of the linearized constraints, because X is a smooth manifold.

*Sanity checks.*
- Linear shifts of the singular time (time translation, scaling, change of mass) cancel in (3.6). They can never give a false result.
- Λ_R is an infimum over generators inside a supremum over B. A minimum of two smooth functions has a downward kink, where (3.6) holds. This is no contradiction. Theorem 3 says that such kinks cannot be present at *every* point of an open set.
- If a nearby datum has Λ_R = +∞, then 𝒪 is not a bad open set. So trapping or dispersal that saves null infinity needs no further treatment.

### 3.4 The statement "at each bad continuity point" is not sufficient [PROVED]
**Proposition 3.4.** There is a bounded, positive, lower semicontinuous function Λ on [0,1] such that at every continuity point x of Λ, limsup_{x′→x}(Λ(x′)−Λ(x))/|x′−x| = +∞. The same holds with "earlier" in place of "later".
*Proof.* Let f be continuous and Lipschitz on no interval, 2 ≤ f ≤ 3. Put E_j = {x : f(x′) ≤ f(x)+j|x′−x| for all x′ with |x′−x| ≤ 1/j}. E_j is closed. If E_j contains an interval, f is Lipschitz on short subintervals, a contradiction. So E_j is nowhere dense. Λ := f−Σ2^{−j}1_{E_j} is lower semicontinuous, since −1_{E_j} is, and the sum converges uniformly. It is discontinuous exactly on E = ∪E_j. If x ∉ E, there are x′ → x with quotient of f larger than any j. By continuity of f and density of the complement of E, one can take x′ ∉ E. There Λ = f. For "earlier", use f(x′) ≥ f(x)−j|x′−x| in E_j. ∎
- So the restriction to the residual set F, which is free of charge in Theorem A, is lost here. (3.2) and (3.6) are needed on open sets. This is the price for a weaker conclusion.
- *Ordinal induction* fails for the same reason. One can increase Λ again and again along a convergent sequence. At the limit, semicontinuity permits a fall below all earlier values.
- "At each bad x the time changes at infinite rate, with either sign" is also not sufficient. A Weierstrass function has this property at each point. The *same* sign is needed on an open set.

### 3.5 Monotone families [PROVED, no progress]
- *Scaling:* Λ(λx) = λΛ(x). So Λ is continuous and strictly increasing along scaling orbits, with finite rate, and the points F are invariant under scaling. No contradiction.
- *Any family with monotone Λ* has at most countably many jumps. This allows a bad interval of parameters. An amplitude ordering helps only if the family leaves the bad set, which is the original question.

### 3.6 Which instability is sufficient
Let x be a bad datum whose visible singularity forms at local scale s → 0. Let a perturbation of size ε grow like ε s^{−λ} in units of the scale. It is of order 1 at s_ε = ε^{1/λ}. After that the evolution is different. Suppose the time of loss changes by τ_±·s_ε^ς + o(s_ε^ς) for the two signs of the perturbation. Here ς > 0 converts local scale into retarded time at infinity (ς = 1 if there is no redshift along the outgoing cones). A linear part in ε is allowed and cancels.

**Proposition 3.5 [PROVED under this law].** (3.6) holds if **λ > ς/2 and τ₊+τ₋ < 0.** (3.2) holds, for d comparable to ε, if λ > ς and one of τ_± is negative.
*Proof.* s_ε^ς/ε² = ε^{ς/λ−2} → ∞ if λ > ς/2; s_ε^ς/ε = ε^{ς/λ−1} → ∞ if λ > ς. ∎

| outcome after the growth phase | status under Theorem 3 |
|---|---|
| null infinity complete, for example the singularity is hidden and S1, S4 hold | the datum is not in a bad open set: done |
| again naked, earlier on average | contradiction with (3.3): done |
| again naked, later on average | allowed by Theorem 3. Excluded by the version with Λ_R^* if the gain is uniform near x |
| again naked, same time up to O(ε²) | allowed |

**Comparison with S3.** S3 needs control up to a trapped surface that surrounds the end of P, uniform in all directions. Here one needs the sign of one number. The nonlinear phase after s_ε has bounded length in units of the scale. The price: the property is required on an open set of bad data, and in a Hilbert class.

---

## 4. Tests against the known examples

| example | what the arguments must do | result |
|---|---|---|
| Self-gravitating sigma model with a stable naked solution (STABLE_NAKED.md) | must not prove censorship | Theorems 1 to 3 hold for it. (3.2) and (3.6) fail: there is no growing mode except the time shift. Its rate 1 gives a linear change of Λ, which cancels. **Consistent** |
| **Singh–Zheng, 2605.16235** [abstract]: Christodoulou's C^{1,α} naked solutions are stable under spherical perturbations of the same regularity | must not prove censorship in C^{1,α} for Einstein–scalar field | the perturbations decay in units of the scale, so (3.6) is not available. **Consistent. This is the strictest test:** the theory satisfies the null energy condition and has no angular potential. So (3.6) must use the *smoothness of the datum itself*, or non-spherical perturbations |
| Christodoulou 1999, rough class | instability by exterior pulses | exterior perturbations do not change the past of the singular point. They give no "earlier". Theorem 3 does not reproduce this proof. The two mechanisms are different |
| Rodnianski–Shlapentokh-Rothman, vacuum, limited regularity | outside smooth X | no statement. By analogy with the previous rows, stability in their own regularity class is possible |
| Dust with two crossing layers ([Red] 3.4) | must not prove censorship | the crossing time is a smooth function of smooth data if the speeds differ. (3.6) fails. **Consistent** |

**Where vacuum is used.** Theorems 1 to 3 use the null energy condition, Cauchy stability, and semicontinuity only. They hold for matter models in which censorship is false. **All information specific to vacuum must enter through (3.6), and nowhere else.** This shows that no soft argument can finish the proof.

---

## 5. Strongest theorem and first unproved line

**Strongest theorem (Corollary 3.3, PROVED).** In a Hilbert class of vacuum data with Cauchy stability, (E) implies generic weak censorship, in the sense Λ = ∞ on a residual set.

**(E) First unproved line [OPEN].** *For arbitrarily large R, each bad open set 𝒪 has a nonempty open part in which each x lies on a C² curve γ of vacuum data with (3.6).*

**What must be true for (E).**
1. *A growing direction at each such x*, with rate λ > ς/2 in units of the scale. If the solution is stable except for shifts and scaling, (E) is false. For smooth vacuum data nothing is known at a general singularity. Theorem 3 of [Eps] gives only that the background is far from flat at many scales.
2. *A sign.* The change of Λ_R after the growth phase must be negative on average. For one threshold solution this is a finite computation. In general I know no monotone quantity that gives it.
3. *A conversion exponent* ς < 2λ on the outgoing side. This requires bounds on the outgoing cones near P up to infinity. This part of the difficulty of S1 returns here.

**What does not need to be true.** Regularity of the past cone; blueshift larger than loss; an enclosing trapped surface; S1 and S4 as separate statements; a gain that is uniform in k.

**If (E) holds,** generic complete null infinity follows directly for the Hilbert class. It does not follow that the generic singularities are inside black holes, and there is no statement about codimension.

**If (E) fails,** Theorem 3 still describes the failure. There is a dense set of bad data y in an open set where no small perturbation brings the loss forward by more than a linear term plus O(ε²). At these data every instability has rate λ ≤ ς/2, or it delays the loss on average, or it leaves the time unchanged to order ε². **So a robust counterexample to censorship must contain "one-sided" data.** This is a necessary condition that can be tested on candidates.

**Smallest useful next problem.** Take a smooth naked threshold solution with one growing mode (spherical scalar field). Restrict to perturbations whose outcome is again a naked solution or a later loss. Compute ς, τ₊, and τ₋. For the known critical solution the growing mode leads to dispersal or to a black hole, so row 1 of the table in 3.6 applies and the computation does not test (E). The test needs a naked solution with at least two growing modes, with data restricted to the surface on which the first loss stays naked.

---

## 6. Prior work

| channel | query or object | found |
|---|---|---|
| arXiv, abstracts | cosmic censorship in math.AP (57 records, newest 14 titles read); with "Baire" (1, unrelated: Kerr–AdS, 2007.12614); with "gluing" (1: 2506.16117); naked singularity with "gluing" (5) and with "vacuum" and "instability" (5); trapped surfaces with "gluing" (6); Ekeland with "blow-up time" (0) | no use of semicontinuity or a variational principle for the time of loss |
| arXiv, read as abstracts | 2605.16235, 2607.07134, 2204.09855, 2506.16117, 1207.3164, 2611.14315 | used in Sections 2 and 4 |
| Web | 5 queries (genericity and semicontinuity; gluing instability; Ekeland and blow-up time; one that names Physics Commons and Hexagon; proximal density) | Lipschitz dependence of the blow-up time for the supercritical quadratic wave equation (2109.11931, from a search summary): this is the behavior that makes (3.6) fail for stable blow-up |
| Zenodo, GitHub | 4 and 3 phrase queries | 0 records |

*Limits.* No systematic full-text search. Physics Commons and Hexagon were reached only by web search. The first set of arXiv queries returned nothing because of a formatting error; I repeated the main ones. The results in 3.2 and 3.3 are short applications of classical theorems. **No claim of novelty.**

## 7. Hostile pass

- 7.1 Theorem 1, step 2: η and the generator of C must be tangent at q. If q is at the edge of T_c, the argument needs a neighborhood of T_c in W. This holds for c > V(u₁). Theorem 1 (ii) needs the hypothesis J⁺(Ω)∩T_c∩{u ≤ u₀} = ∅ for x′. It excludes only trapped surfaces that influence the early exterior region.
- 7.2 (BG) is a strong hypothesis. For backgrounds with growing rescaled geometry Λ₀ = ∞ is possible, and then Proposition 1.2 says nothing. Theorem 1 still holds.
- 7.3 Theorem 3 needs (X2) in a Hilbert class. Cauchy stability holds in H^s for s large, but in the topology of H^s with C² closeness on compact sets. This is sufficient for [Red] Lemma 2.1.
- 7.4 For C^∞ data only the first-order criterion (3.2) is written here. d is then a Fréchet metric, for example Σ2^{−j}min(1,‖·‖_{H^j}). Directions with very fast growing H^j norms have d(εh)/ε unbounded, so (3.2) must be checked with d itself.
- 7.5 Residual in H^s does not imply residual in C^∞.
- 7.6 (E) is a statement on open sets of bad data, which should be empty. So (E) is true if censorship is true. As in [Red] 10.3, this is unavoidable. The value of (E) is that its conclusion is weaker than S3, not that it is independent of the conjecture.
- 7.7 The law in 3.6 is an assumption on the outcome. For a chaotic sequence of scales there may be no single λ or τ_±. (3.6) itself does not need the law; one sequence ε_k is sufficient.
- 7.8 Λ_R for one R must see the change. The supremum over B can remove an "earlier" loss if the change affects only some B. For a visible singularity all late ingoing cones are affected, but I did not prove this.

**Implication:** trapping by hand at small scales is excluded in smooth classes. The local part of the conjecture can be replaced by one sign statement for an instability: small opposite perturbations make the loss earlier on average.
**Verdict: good** for the plan, because the target is weaker and S1 to S4 are not needed as separate inputs. **Neutral** for the conjecture, because the existence of a growing direction at a general vacuum singularity is as open as before.

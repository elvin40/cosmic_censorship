# Referee report on NEXT_INTERIOR.md, Theorems A, B, and C (2026-12-30)

One referee, one session. The reviewed files were not changed. "IP" = INTERIOR_PROOF.md. Its Theorem 3 (k ≥ 6), with the estimates of IP Section 5, is assumed and not refereed here. Scripts and logs: `review_next_interior/`. All computations are floating point and prove nothing rigorous.
The referee is the same kind of author as the writer of the text. Agreement between us is weaker evidence than agreement with a human specialist.

## 0. Verdicts

| no. | item | verdict |
|---|---|---|
| 1 | notion of convergence, definition of the set | **CORRECT WITH REPAIR.** The set 𝒮(ε) prescribes a rate. With the example ρ = 0.6 it does not contain all converging solutions, and "it contains the solutions of IP Theorem 4" is false. Repair in 1.3 |
| 2 | each line parallel to Y meets the set at most once | **CORRECT** in the small ball, with the union over small parameters included. False in general for large parameters (counterexample in 2.4) |
| 3 | closed | **CORRECT** |
| 4 | nowhere dense and shy | **CORRECT**, in the chart Ψ; wording repairs |
| 5 | random perturbations | (iii) **CORRECT** as stated. The short form "noise with a component along Y" is **WRONG** in general, and **CORRECT** for Gaussian noise (proof in 5.3) |
| 6 | asymptotically flat data | corollary 5.2 **CORRECT** as a conditional statement. The datum x_\* is only outlined; a short direct construction is in 6.2 |
| 7 | input (Y) | **CORRECT WITH REPAIR** of the citation. Claimed by four unrefereed works, not established. Less is needed than is assumed |
| 8.1 | Lemma 3, Theorem B | **CORRECT**, given (M′), (G) |
| 8.2 | Theorem C, trapped side and hypersurface | **CORRECT WITH REPAIR**, given (M′), (G), (U) |
| 8.3 | Theorem C, regular side | **GAP.** First failing line: 4.5, proof step 2, "After slice N the domain of dependence is a compact set of a development close to that of an element of 𝒦₋". It fails for a ball of fixed radius ξ₀′ > 1. A weaker statement survives |
| 9 | linear program | output reproduced exactly. **WRONG as stated**: the stored field has rate 0.636 and not 0.789, too small for the conclusion at k = 3. A new run gives about 0.756, and then the conclusion holds |

---

## 1. The exact statement

### 1.1 What is defined
- Data: x = (h, ϕ, ∂_τh, ∂_τϕ) on the ball B′, in H^{k+2}×H^{k+1}, with constraints and wave gauge V = 0. For k = 6 this is **H⁸×H⁷**. The headline "k ≥ 6" does not show this loss of two derivatives.
- x ∈ 𝒮(ε) means: ‖x‖ ≤ ε, and for some θ with abs(θ) ≤ C′ε the changed data u₀(θ;x) satisfy ‖Φⁿ(u₀)‖_{X^k(B)} ≤ C′ερⁿ for **all** n ≥ 0.
- So "converges" means: exponential convergence with a prescribed rate and a prescribed constant, from the first slice on, in H^k on slices of one fixed type, after a change of coordinates from a finite family.

### 1.2 First failing line for the headline
Section 3.1 permits any ρ > e^{Ks_{k−2}} and gives ρ = 0.6 as example. It then says that 𝒮(ε) consists of "the data that converge to (λ²g₁, φ₁+c)" and that "it contains the solutions of IP Theorem 4".
- The numerical polar l = 2 modes have modulus 0.970. A solution with such a component converges, but not like 0.6ⁿ. So it is not in 𝒮(ε).
- IP Theorem 4 has the rate c < c₀, and numerically c₀ < 0.0174, that is, ρ > 0.970. So for ρ = 0.6 the containment is false.

The proof of (i) does not depend on this. Only the meaning changes: for ρ = 0.6 the theorem excludes fewer data than the text says.

### 1.3 Repair, which also gives a stronger theorem
No rate is needed.

*Definition.* Let E_u be the spectral space of S in Z for abs(z) > 1, and P_u its projection. Let G_u ⊂ E_u be the span of the residual gauge modes in E_u. Let 𝒮\*(ε) be the set of x with ‖x‖_{X^{k+2}(B′)} ≤ ε for which there are parameters abs(θ) ≤ C′ε (a gauge parameter v for G_u, σ, and c_φ) with **‖Φⁿ(u₀(θ;x))‖_{X^k} ≤ C′ε for all n ≥ 0**.
So the solution only has to stay near solution 1. Convergence at any rate, or without a rate, is included, as long as the solution never leaves this ball.

*Proof that lines meet 𝒮\*(ε) at most once.*
1. Only finitely many multipliers lie outside a circle of radius below 1. So there is ρ_c > 1 with no multiplier in 1 < abs(z) ≤ ρ_c. Put r = ρ_c^{n₀} > 1. For large n₀: ‖Σ(1−P_u)‖ ≤ r/4 on X^{k−1} and X^{k−2}, abs(Σp) ≥ 4r·abs(p) on E_u, and (5.9) of IP holds with the factor r/4.
2. (5.8), (5.9), and (4.1) of IP need only that both orbits are small. So the cone condition of IP 5.5 step 3 holds at each step. If M_n ≤ abs(a_n) for one n, then abs(a_n) grows like (3r)ⁿ. This contradicts abs(a_n) ≤ CC′ε. So abs(a_n) ≤ M_n for all n, D_n ≤ M_n/η, and M_{n+1} ≤ (5r/8)M_n. As in REVIEW_INTERIOR_PROOF.md 5.4,
 (1.1) abs(P_uΠd₀) ≤ Cε‖d₀‖_{X^{k−1}}. The terms Σ^{−n−1}e_n are ≤ Cε(5/32)ⁿ‖d₀‖, so the sum converges although r > 1.
3. Constant scaling and the shift of φ commute with Φ exactly (up to the sign of c_φ). So one can set σ = c_φ = 0 and change only C′. The remaining parameters move data along G_u, up to O(ε).
4. For x = Ψ(z+pY), x′ = Ψ(z+p′Y): d₀ = hY+Σ(v−v′)_iG_i+O(εM), M = abs(h)+abs(v−v′). So cM ≤ abs(P_uΠd₀)+CεM ≤ C′′εM, and M = 0. ∎

The Lean theorem has r < 1 and decaying orbits. It covers the original version and not this one. The change is only the argument in step 2.
For this version (Y) must have abs(z_Y) > 1. This is what the text assumes.

### 1.4 Dependence on the family of coordinates
The text is right that the general class is not covered, and it names the correct line. For arbitrary small wave coordinates, d₀ = hY+g+O(ε(abs(h)+‖g‖)) with a gauge element g that need not be in span(G_i). Then (1.1) gives only abs(h) ≤ Cε‖g‖ and not h = 0.
- *Cost.* 𝒮(ε) is not shown to be invariant under diffeomorphisms. "Almost every perturbation does not converge to solution 1" is proved only for convergence that is visible in this finite family of coordinates and on these slices.
- *Repair that I expect to work (not written in full).* Let F be any small wave map such that F_\*g stays near g₁. The maps F_v∘F^{−1} are wave maps from F_\*g to g₁ near the identity. They solve a wave equation whose growing modes are exactly the fields W_i, because W ↦ (𝓛_Wg₁, Wφ₁) has only rotations as kernel. The selection argument of IP 5.4 gives a v for which F_v∘F^{−1} stays near the identity. So (F_v)_\*g stays near g₁, and F reduces to the finite family. One needs the analog of IP Theorem 2 for vector fields at one more derivative. It should follow, since 𝓛_Wg₁ controls W up to a finite-dimensional space. Cost: one or two derivatives. Probability 85 %.

**Verdict: CORRECT WITH REPAIR.**

## 2. "At most once"

### 2.1 My derivation before reading the proof
Put everything that is not decaying (E) in the vertical direction. The stable set in Z is a graph b = β(f) over {Pf = 0}. Two points that differ only by an element of E have the same f, so they coincide. A line in a direction inside E therefore meets a graph at most once. No bound on the slope is needed for this.
The small parameters θ also move data inside E, along G_i, up to an error. The set is thus the projection of the graph along span(G_i). The same argument gives h = 0 and θ = θ′ if there is no error. With an error O(ε(abs(h)+abs(θ−θ′))), one needs in addition that the graph is flat enough: slope times error below the transversality constant. The slope O(ε) of the review is more than enough. Slope below 1 in adapted norms, as in (3.2) of the text, is also enough.

### 2.2 The three points that decide
1. *Does it matter that E is larger than span(Y)?* No. The proof uses the whole of PΠd₀, not its Y-component. Unknown further modes in E are harmless, because d₀ has no component of order one along them.
2. *Does the union over symmetries destroy the transversality?* Not for small θ. The needed fact is that Y, G₁,…,G_m are linearly independent. This is exactly (Y). If Y were a gauge mode, the claim would be false.
3. *Is Lemma 1 correct?* Yes. I checked: (a) F_v = identity at v = 0, so e = 0 there; (b) ∂_v(F_v)_\*g = 𝓛_{W_i}g₁+O(ε) in H^k of space-time, after a loss of one derivative; (c) the trace is in X^{k−1}; (d) the mixed term is ≤ C·abs(v)·‖x−x′‖_{X^{k+1}} with abs(v) ≤ Cε. Two derivatives of room are sufficient. The regularity H^{k+2} for F_v is even one less than one obtains.

The inequalities in the proof of (i) are correct, in the order ν, then ε₀. C′ must be fixed before ε₀. The text does this.

### 2.3 Entire line or neighborhood
𝒮(ε) is by definition a subset of a small ball. "Each line meets it at most once" is true for the entire line only because there is nothing outside the ball. The theorem says nothing on data that leave the neighborhood and converge later, or that start far away.

### 2.4 Counterexample for large parameters
`toy.py`, part 1. Stable set = one point 0 in ℝ². Group = rotations about (1,0). The orbit of 0 is tangent to the g-axis at 0, so Y = ∂_y is transversal to it. The line g = 0.1 meets the orbit at y = 0.005 (θ = 0.10) and at y = 1.995 (θ = 3.04). So the statement is true for small θ and false for the union over the full group. For a non-closed orbit on a torus the union is not even closed.
So the bound abs(θ) ≤ C′ε is an essential hypothesis. The summary line 0.1 of the text must contain it.

**Verdict: CORRECT**, local in the data and in the parameters.

## 3. Closedness
Let x_j ∈ 𝒮(ε), x_j → x in X^{k+2}(B′). The parameters converge along a subsequence. By Lemma 1, u₀(θ_j;x_j) → u₀(θ;x) in X^{k−1}. The bounded maps Φⁿ are continuous in X^{k−1} on the small ball of X^k. By induction on n all iterates converge in X^{k−1}. The X^k bound passes to the limit, since closed balls of X^k are closed in X^{k−1}. The same proof works for 𝒮\*(ε). The set is closed in X^{k+2}, also relative to the closed ball ‖x‖ ≤ ε.

**Verdict: CORRECT.**

## 4. Nowhere dense and shy
- 4.1 *Nowhere dense.* A closed set with an interior point contains a segment in direction Y. So it has empty interior. Correct.
- 4.2 *Shy.* The set is closed, so Borel. Take Lebesgue measure on {pY: 0 ≤ p ≤ 1}. Each translate of the set has measure zero, because it meets the segment at most once. This is the definition of a shy (Haar-null) set in the separable space Z^{k+2}. Correct.
- 4.3 *Local or global?* A bounded set can be shy, so the word is used correctly. The correct reading is "a shy subset of a small ball". It does not say that data in general avoid the singular behavior. The complement is prevalent in the ball only.
- 4.4 *Dependence on the chart.* The data form a nonlinear manifold, and shyness is not invariant under general nonlinear maps in infinite dimensions. Here this is harmless: the proof uses only x_p−x_{p′} = (p−p′)Y+O(ε)abs(p−p′). So the set is shy in each C¹ chart with this property. The text should say this.

**Verdict: CORRECT.**

## 5. Random perturbations
- 5.1 (iii) as stated, with the hypothesis "the conditional law of p given z′ has no atoms", is Fubini and is correct. The event is restricted to ‖Ψ(z)‖ ≤ ε.
- 5.2 *"The noise can be C^∞ with a component along Y"* is not sufficient for a general measure. Counterexample (`toy.py`, part 3): y′ = 100(y−f²)+0.01f², f′ = 0.1f. The stable set is y = f². If f is random and y := f², then y has a continuous law, and all samples are on the stable set.
- 5.3 **For Gaussian noise it is sufficient.** By (1.1), Y can be replaced by any fixed direction V ∈ Z^{k+2}(B′) with P_uΠV ∉ G_u: then d₀ = hV+Σ(v−v′)_iG_i+O(εM), abs(P_uΠd₀) ≥ c_VM−CεM, and M = 0 for ε ≤ ε₀(V). Now let z be a centered Gaussian variable in Z^{k+2}, and ℓ a continuous functional on E_u that is zero on G_u and not on Y, with Var ℓ(P_uz) > 0. Let V be the covariance of ℓ(P_uz) with z. Then z−ℓ(P_uz)V/Var is independent of ℓ(P_uz), and ℓ(P_uV) = Var > 0. So almost surely Ψ(z₀+δz) ∉ 𝒮\*(ε), for each fixed z₀ and all δ > 0, if ε ≤ ε₀(V). The size ε₀ depends on the shape of the noise and not on δ.
- 5.4 (5.3) needs the constant O(ε) of the review. The inequality (3.2) of the text, with the constant 1 in front of the stable part, gives only directions V near E.

**Verdict: (iii) CORRECT; the summary needs one of the two hypotheses.**

## 6. Asymptotically flat data
- 6.1 *Proved:* for a curve x_p near x_\* with x_p−x_{p′} = (p−p′)Y+O(ε)abs(p−p′) on B′, the restriction to B′ is in the set for at most one p. I agree. This uses the difference version of the condition, which the text states. Geometric data must first be completed by lapse and shift so that V = 0; this is algebraic.
- 6.2 *Only outlined:* existence of x_\*. The quoted source for the exterior works with characteristic data. Its abstract says that no space-like asymptotically flat realization is claimed. The other source (Kuang, Corollary 8) assumes standard local well-posedness.
 *Direct construction.* Take the slice of solution 1 up to the sphere ξ = ξ₁′. This sphere is not trapped (1−2m/r ≥ 0.567 on C, and by continuity for ξ₁′ near 1). Continue the slice in spherical symmetry with γ_ss = 1 and prescribed smooth functions 𝐤_ss, φ_s, π. The constraints are an ordinary differential equation for r and 𝐤_ϑϑ. Cut φ_s and π off to zero over a short interval. The change of m is small, so 1−2m/r stays positive. After the cut the data are vacuum. By Birkhoff's theorem they lie in a Schwarzschild exterior with r > 2m, and a space-like slice in it goes to spatial infinity. This gives a smooth asymptotically flat x_\* that contains B′. No unrefereed input except RT is needed. The same ordinary differential equation gives Ỹ.
- 6.3 *Not proved:* a statement on almost every asymptotically flat perturbation (this needs a chart of the asymptotically flat constraint set), the regular side, and the trapped side. The text says so for the last two.
- 6.4 Section 1.4 says "for almost every small perturbation of **threshold data**". The theorem covers data near solution 1 on B′ only. For threshold data that approach solution 1 later, one must apply it on a late slice and show that some initial direction maps to a direction V as in 5.3. This is plausible by solving backward, but it is not written.

**Verdict: CORRECT as a conditional statement.**

## 7. The input (Y)
- 7.1 *What is needed:* one element Y ∈ E_u that is not in G_u. This means: smooth on B′ (automatic in E, by IP Theorem 2), satisfies the linearized constraints, V = 0 after a gauge change, and not a residual gauge mode. Spherical symmetry, simplicity, a real multiplier, exactness of the count, and the value 2.674 are **not** needed. For a complex multiplier take the real part of an eigenvector.
 For the original 𝒮(ε) with ρ < 1 even abs(z_Y) > ρ is sufficient.
- 7.2 *The two exclusions are essential.* Gonçalves finds four roots with positive real part. One is gauge (time translation) and two violate the constraints. So an eigenvalue outside the unit circle alone is not enough.
- 7.3 *Status.* Claimed: Gonçalves (Zenodo 25547669), Hernanz (GitHub), Matuzas (Zenodo 25566023), Kuang (issue 8444). All are computer-assisted and unrefereed. RIGOR.md 2.2 says this. Kuang's text says "no human has read it". The values agree (abs(z_Y) = 100.1535). The project's own reading (`papers/ZENODO_THRESHOLD.md`) calls the first one a credible proof and did not rerun it. So Theorem A is **conditional** on an unrefereed input. "PROVED, given (Y)" is acceptable only if the condition is always repeated. The plain-meaning sentence 0.7 omits it.
- 7.4 *Best source.* Gonçalves: same background, same coordinates, modes analytic across C. The other three use data on outgoing null cones, and the transfer to the slice B′ is not written. Data slightly beyond C can be extended to B′ by u = z^{−n}Sⁿu (REVIEW_INTERIOR_PROOF.md 9.1).
- 7.5 *Position in Z.* The passage to the gauge V = 0 is correct: 𝒢 is S-invariant, the spectral projection at z_Y passes to Z/𝒢, and its value on the mode differs from the mode by an element of 𝒢. The text should add one line on why 𝒢 is closed (𝓛_Wg₁ controls W up to a finite-dimensional space).
- 7.6 The conclusion depends on IP Theorem 3 (ii), whose estimates (5.3) and (5.9) are the less certain part.

## 8. Theorems B and C

### 8.1 Lemma 3 and Theorem B
I checked the following.
- *(4.1).* n₀ even gives a positive multiplier Z. (M′) and (G) give that z_Y is simple in Z, so ΣY = ZY. 𝖲 and 𝖢 belong to G^<. Averaging R over O(3) is legitimate.
- *(4.2), (4.3).* They follow from (4.1), (5.8), (5.9) of IP for orbits below a size that does not depend on n. So orbits of size δ₀ are permitted if δ₀ is below the radius of these estimates.
- *Lemma 3.* The backward sums converge as claimed. The initial term of g^< and c tends to 0 because these parts grow at most like (Z/16)ⁿ. Uniqueness and the resulting spherical symmetry are correct.
- *Step 2.* The ratio V_n/abs(a_n) satisfies q_{n+1} ≤ q_n/2+C, uniformly bounded. The sum of η_n is O(ε₀+δ₀), so a_n = hZⁿ(1+O(ε₀+δ₀)) without a loss that depends on n.
- *Step 3.* If abs(π_n) ≥ ½, then abs(π_{n+1}) > 1. The degree argument works.
- *Step 4.* The compactness argument is correct, and it gives existence of û(α) for the needed α.
- *Remark.* The side remark in (U), that one fundamental domain is sufficient "because earlier slices belong to the same solutions", needs one more line if G^> ≠ 0. An earlier slice of û(α) has in general a nonzero G^>-component, so it is û(α′) only after a change of gauge. (U) as stated, for all abs(α) ≤ 2δ₀, avoids this.
- *Wording.* "One of two spherically symmetric solutions" (0.2) must be "one of two one-parameter families".

**Verdict: CORRECT, given (M′) and (G).** It is a standard unstable-manifold argument with gauge parameters.

### 8.2 Theorem C, trapped side
Correct: 𝒦₊ is compact, strict trapping is stable in C²×C¹, the ball on slice N lies in the evolved region, and the size is e^{−Kn₀N} ~ abs(h)^{1/λ_Y}. *Repair:* the development must be that of the data on **B′**, since the slices are changed by F_v.
p\* is unique by item 2, and it is Lipschitz by step 4, which is correct. So the threshold part 𝒮 is correct, and 𝒯, ℛ are open.

### 8.3 Theorem C, regular side: first step that does not follow
Claim of the text: for p < p\* the closed future domain of dependence of a ball {ξ ≤ ξ₀′}, ξ₀′ > 1, is regular.
- The boundary of this domain is an ingoing null cone u₋ = const > 0. Since u₋ = (ξ−1)e^{−μτ}, it lies on later slices at
 ξ−1 = (ξ₀′−1)e^{μτ}.
 It leaves the ball B after finitely many steps, while N → ∞ as p → p\*.
- So at slice N the domain of dependence of the first ball is **not** contained in the domain of dependence of B. It also contains the region outside the past cone, at distances between e^{−Kn₀N} and ξ₀′−1 from the former singular point, up to and beyond the place of the future light cone of O.
- Theorem B gives no estimate there. It controls slices of B only. No theorem on that exterior without symmetry is assumed. (U) does not help: it concerns the state at exit on B.
- Size of the effect: e^{μ·2πn₀N} ~ abs(h)^{−(1−κ)/λ_Y} = abs(h)^{−0.2296}. A ball with ξ₀′−1 = 0.01 is at ξ−1 = 0.24 on the exit slice for abs(h) = 10^{−6}, and at 5.7 for 10^{−12} (`toy.py`, part 5; linear formula). RT's coordinates end at ξ−1 = 0.025.

*What survives.* Take the radius ξ₀′ = 1+c·abs(p−p\*)^{(1−κ)/λ_Y}, in the coordinates changed by F_v. Then the domain of dependence at slice N is inside {ξ ≤ ξ₀} for one ξ₀ from (U) that is uniform on 𝒦₋ (compactness). It is regular, and both bounds for M_R in (4.6) hold for it. So a singular point is excluded in the domain of dependence of a ball that contains the past cone section of the former singular point with a margin that **shrinks to zero** at the threshold.
- The phrase "in coordinates O(ε₀)-close to (τ,x)" is false after slice N, where the solution is no longer near solution 1. Delete it.
- Consequently 0.3 ("data with a regular domain of dependence"), 1.2 ("a complete local description"), and 5.5 ("the region around the former singular point is regular") must be weakened. For a fixed ball one needs a stability theorem for the exterior region of solution 1 up to its future light cone, plus the later regular evolution, without symmetry. This is a new hypothesis, not contained in (M′), (G), (U).
- The trapped side is not affected.

**Verdict: GAP on the regular side; the weaker statement is CORRECT, given (M′), (G), (U).**

### 8.4 The hypotheses
(M′) is numerical only. (U) is claimed in spherical symmetry for data on null cones, in works that are not refereed. Its transfer to the slice B is not written, as the text says. (G) is unchecked; no complete list of gauge rates exists. Statement 4.5.2 is labeled FORMAL, correctly.

## 9. The linear program (Section 6.3)
I reran `escape.py` and `escape_check.py` on copies. All printed numbers agree with the logs.
- 9.1 *What the scripts show.* On a grid of 57,072 points, the field with 90 coefficients has ℓ > 0 and rate ≥ 0.789. Along 25 geodesics, 726 steps, the rate holds.
- 9.2 **The stored field does not have this rate between the grid points.** `fine_check.py`: the minimum of the rate is **0.636** at τ ≈ 5.84, ξ ≈ 0.94, in the direction p_v/p_u → 0. `ray_check.py` confirms this without the author's code and without a background derivative: 0.6360. On the author's own grid the same quantity is 0.791. The bad set is small (about 1.5·10^{−2} of the points in this limit direction).
- 9.3 *Consequence.* For k = 3 one needs a rate above 1/(2.5(1−κ)) = 0.6516. With 0.636 one gets p ≥ 1.590 and λ ≤ +0.024. So the stored field does **not** support "λ ≤ −0.21", and it does not give decay at k = 3.
- 9.4 *The statement can be saved with a smaller number.* `relp.py` repeats the program with a finer grid. The new field has rate ≥ 0.756 on a different grid of 1.7 million points. Then λ ≤ −0.16 for k = 3. This is NUMERICAL. The margin 0.21 in the text must be replaced.
- 9.5 This does not affect Theorems A, B, C. The statement concerns principal symbols of a test field only.

**Verdict: WRONG as stated (0.789), repairable (about 0.75).**

## 10. What I would sign

**Statement 1** (assume the Reiterer–Trubowitz theorem, the estimates of IP Section 5 for k ≥ 6, and (Y)). *There are ε₀ > 0 and C′ as follows. Consider perturbations of solution 1 on a ball slightly larger than its past cone, of size ≤ ε₀ in H^{k+2}×H^{k+1}, without symmetry, that satisfy the constraints and the wave gauge condition. Let 𝒮\* be the set of those data for which, after a scaling, a shift of the scalar field, and a change of coordinates from an explicit finite-dimensional family, all of size ≤ C′ε₀, the solution stays C′ε₀-close to solution 1 in H^k×H^{k−1} on all later slices. Then 𝒮\* is closed, and each line in the direction of the growing mode meets it at most once in the chart Ψ. So 𝒮\* is nowhere dense and shy. A perturbation avoids 𝒮\* almost surely if its component along Y has a conditional law without atoms given the rest. The same holds for a Gaussian perturbation, smooth or not, whose growing component modulo gauge is not identically zero, with ε₀ depending on the covariance. No assumption on non-spherical modes is needed.*

**Statement 2** (assume also (M′), (G), (U)). *In such a neighborhood the threshold set is a Lipschitz hypersurface p = p\*(f). For p > p\* the development contains a trapped surface with area radius comparable to abs(p−p\*)^{1/λ_Y}. For p < p\* the domain of dependence of a ball with margin c·abs(p−p\*)^{(1−κ)/λ_Y} beyond the past cone section is regular, with maximal scalar curvature comparable to abs(p−p\*)^{−2/λ_Y}.*

**Not covered:** data far from solution 1; solutions that leave the neighborhood and return; singularities of another type; other wave coordinates (1.4); a fixed ball on the regular side; weak cosmic censorship.

**Plain meaning.** The main claim is right in a small neighborhood: a random disturbance almost surely prevents the solution from staying near the critical solution. The proof is short because the unstable direction and the coordinate changes lie together in the finite list of exceptional directions. The two-sided picture is right on the trapped side. On the other side, it is proved only for a region that shrinks as one approaches the threshold.

## 11. Probabilities (survives a specialist, given IP)

| statement | probability |
|---|---|
| Theorem A (i)–(iii) as literally defined, given (Y) | 93 % |
| Statement 1 (no rate, Gaussian noise), given (Y) | 90 % |
| independence of the coordinate family (1.4) | 85 %, not written |
| Theorem B, given (M′), (G) | 90 % |
| Theorem C as stated, given (M′), (G), (U) | not proved. That it is true: 75 % |
| Statement 2, given (M′), (G), (U) | 85 % |
| (Y) is true | 99 %. That at least one of the existing computer-assisted proofs is complete: 90 % |
| rate above 0.6516 exists for the symbol (9.4) | 95 % |

The confidence in IP Theorem 3 (87 % in the earlier review) multiplies all rows that use it.

## 12. Repairs in order of importance
1. Theorem C, regular side: shrinking radius, or an exterior hypothesis (8.3).
2. Definition of convergence: use 1.3, or choose ρ above all multipliers of modulus below 1, and delete "ρ = 0.6" as example (1.2).
3. Replace 0.789 and 0.21 in Section 6.3 (9.2 to 9.4).
4. State in 0.1 and 0.7: small neighborhood, small parameters, (Y), k+2 derivatives (1.1, 2.4, 7.3).
5. Noise: conditional law without atoms, or Gaussian (5.2, 5.3).
6. Write 1.4 and 6.2 in full.

## 13. Not checked
- IP itself, by instruction. No program of the four mode-count works was run. For this report I read the Zenodo abstracts and the issue text only.
- (6.1) and 6.1.2 of the text: I checked the potential and its Schwarzschild limit by hand, not the scattering interpretation.
- The literature search of the text was not repeated.

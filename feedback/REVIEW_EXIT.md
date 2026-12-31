# Referee report on EXIT_SMALL.md and EXIT_ECHO.md (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One referee, one session. The reviewed files were not changed. Script and log: `review_exit/checks.py`, `checks.log`.
"ES" = EXIT_SMALL.md, "EE" = EXIT_ECHO.md. O = first singular central point, C = {v = V} its past cone, μ = 2m/r, F = 1−μ, a = μ/F, j = h = ∂_r(rφ), θ = Q = r∂_rφ, w = r∂_rh.
The referee is the same kind of author as both writers. Agreement between us is weaker evidence than agreement with a human specialist.

## 0. Verdicts

| no. | item | verdict |
|---|---|---|
| 1 | Claim A for smooth data (EE Theorem 2) | **CORRECT**, given its inputs |
| 2 | Claim A for C¹ data (ES Theorem 1) | **CORRECT WITH REPAIR** of the statement: "C¹ data" must mean j = ∂_r(rφ) in C¹ (or Lipschitz to the left of V). It is false if it is read as φ in C¹ (2.3) |
| 3 | Claim A for Hölder data (ES 1.5, 8.2) | **CORRECT WITH REPAIR** (small): order of constants, and the 1991 criterion for this class (3.8) |
| 4 | ES Lemmas 1, 2, Proposition 1 | **CORRECT** |
| 5 | ES 5.2 to 5.4 (limit, mass decay, no incoming radiation) | **CORRECT**, given NOLIMIT.md 3.1, 3.3, 3.4, and NODUST.md |
| 6 | ES Section 6 (second limit, static, trivial), Theorem 2 | **CORRECT** |
| 7 | ES Proposition 3 | **CORRECT**, given DRIFT.md Theorem 1 |
| 8 | EE Theorem 1 (no concentration) | **CORRECT**. Only input: NOLIMIT.md 3.1 |
| 9 | EE Lemma 2.1 (essential spectrum) and the Addendum | **CORRECT** |
| 10 | EE Theorem 3, inequality (2.5) | **WRONG as derived; CORRECT WITH REPAIR.** The factor ε must be ε + ‖H−H′‖ (5.2) |
| 11 | EE Theorem 4 (entry) | **CORRECT**, given LIMITS.md Theorems 1, 2 |
| 12 | EE Theorem 5 (meager) | **CORRECT** with the repaired (2.5). The repair changes nothing in its proof |
| 13 | EE Theorem 6 | **CORRECT WITH REPAIR** of (U₊), as a conditional statement (5.6) |
| 14 | EE Section 7 (why "every naked echoing solution has a growing mode" did not close) | **CORRECT** as an analysis. It proves no new theorem except Proposition 7, which is conditional |
| 15 | EE Theorem F′ | **CORRECT** as a combination of its inputs |
| 16 | EE Theorem 8 | an outline only; not refereed as a proof |

**I found no gap that stops claim A.** The most serious errors are items 2 (ambiguous hypothesis) and 10 (a false inequality with a harmless repair). The largest remaining risk is in the inputs, not in the two texts.

## 1. Claim A: my derivation

I derived the steps before I compared them.

1.1 *Equations.* With x to the past: j_x = −C_*Q, C_* = aμ/(rF) (a = r_x here), and (C_*)_v = ab(Q²−2μ)/(r²F). From these I get along an ingoing ray
 dw/d log r = (1−2a)w − θ((1+a)θ²−3a), a = μ/F here.
 This is EE (3.1), and it is the same equation as (27.2) of ROUND3_RATE.md with w = rJ. Checked by algebra (`checks.py`, parts 1, 2).

1.2 *Why the mechanism is plausible.* In the linear theory with a regular center, no incoming radiation means φ = 0. Without a regular center there is φ = f(u)/r. Its energy density diverges at r = 0. In the nonlinear problem 0 ≤ μ ≤ 1−g_* excludes exactly this. The limit in both texts is known only for r > 0, so this last exclusion is necessary, and both texts make it.

1.3 *Why a second limit is necessary.* The first limit can radiate. Its mass M(u) at infinity is bounded and nonincreasing, so it is almost constant for u → −∞. The second limit has constant M = M_−, and M_− ≥ M(u) for all u. No mass is lost in the second limit, because m(u,r) = M(u) + O(1/r) uniformly in u.

## 2. Test of claim A against the examples

2.1 **Self-similar family.** For parameter k² the cone has a_C = k², so μ_C = k²/(1+k²). The function j has Hölder order e = k²/(1−k²) at C. In terms of e:
 (2.1) **μ_C = e/(1+2e).**
 So for data of order β the theorem must have ω₀(β) ≤ β/(1+2β) for β < 1/2. ES needs 3ω(1+β) < β for the recurrence step, that is ω < β/(3(1+β)), and it needs further much smaller bounds.

| β | k² of the member of order β | its μ_C | largest ω that the recurrence step permits |
|---|---|---|---|
| 0.01 | 0.0099 | 0.0098 | 0.0033 |
| 0.05 | 0.0476 | 0.0455 | 0.0159 |
| 0.1 | 0.0909 | 0.0833 | 0.0303 |
| 0.25 | 0.2 | 0.1667 | 0.0667 |
| 0.49 | 0.3289 | 0.2475 | 0.1096 |

 - Members with e ≥ β have μ_C ≥ β/(1+2β), which is above every permitted ω. Members with smaller μ_C are not in the class. **Consistent, with a margin.** The linear dependence on β is necessary.
 - ES chooses ε < β/8. This is also below μ_C of every member of the class. So on a member of the class the "core" is the whole cone, and the selection step does not start. This is correct behavior.
 - For Lipschitz j the family gives no example. The smooth self-similar interior k² = 1/3 (ordinary collapse) has μ_C = 1/4. So **ω₀ ≤ 1/4 for smooth data.**

2.2 **ROUND2_SPARSE.md and ROUND2_LOG.md.** In both, the initial profile has no Hölder order at the foot (16.9 and 24.3 there). In ROUND2_LOG.md the profile is O((log 1/h)^{−c−1/2}). Both are outside ES Theorem 1. In addition, μ is small on whole cuts there, so no core exists and the recurrence input (Theorem 23 or 27) fails first. Consistent.

2.3 **The unpublished example** (PRIOR_WORK_5.md 1.2). The field φ is C¹. The datum α/λ = ∂_r(rφ) = j is absolutely continuous and has no Hölder order near the distinguished sphere.
 - ES 4.3 uses that j(u_i,·) is Lipschitz to the left of V. Theorem 27 uses that J = ∂_rj is bounded, also at the vertex. So the theorem needs **j in C¹**, that is, about two derivatives of φ. In X this is f = rφ_v in C¹.
 - ES never says which function is C¹. If a reader takes "φ is C¹", this example **contradicts** ES Theorem 1. The failing line is then 4.3, "j(u_i,·) is Lipschitz near V". **The statement must be repaired.** With j in C¹ the example is consistent.
 - I know the example only as quoted. It is not public.

2.4 **Echoing solutions 1 to 4.** The numbers 0.386 to 0.824 are period means of a = μ/F, not mass ratios. The maximum of a_C is at least the mean, so limsup μ_C ≥ 0.386/1.386 = 0.278 for solution 1. The smallest a_C found on threshold runs is 0.185 (SYNTHESIS.md 10.1). Consistent: the claim concerns the limsup.

2.5 **Dispersing solutions** have no singular point. **Critical solutions** with a very small critical core: the past cone of O passes through the scale of the core at late times, and then μ_C is of order one. Early smallness of μ_C is permitted. Consistent. This is also the content of ES Proposition 3.

2.6 **Slowly drifting rough interiors** (DRIFT.md 2.2, k(t) → 0): the local Hölder order tends to 0. Consistent.

2.7 ES 1.10 says "All naked singularities known in the project have a cone mass ratio of order one". This is **false** for rough data: ROUND2_LOG.md has μ → 0, and the k-family has arbitrarily small μ_C. ES 8.2 says so itself. Insert "smooth".

## 3. EXIT_SMALL, step by step

3.1 **Lemma 1. CORRECT.** ρ is upper semicontinuous, so the maximum exists. s−1 ≤ (δs)^{p₀} and s ≤ 1+2δ^{p₀} follow.

3.2 **Lemma 2. CORRECT.** I get the same estimates.
 - While ρ < r on the ray, dr/dx = a ≥ (r/x)^{2ε}, so r^q−r_b^q ≥ x^q−x_b^q and T ≤ 2x^{2ε}r^q.
 - Case x ≤ 2x₀, r ≤ σx₀: ρ^{p₀} ≤ (2·8^{−p₀} + Cσ^ε)r^{p₀}. Numerically 2·8^{−0.97} = 0.266 and 2^{−0.97} = 0.51. So σ = σ(ε) exists. It is extremely small, but universal.
 - The other two cases need δ ≤ σ/4 and x_b ≤ (1+small)x₀, which is true since x₀^{p₀−1}T_b ≤ ρ*^{p₀}.
 - *Start:* at u_b the same bound gives ρ(u_b) ≤ 2.1ρ* < 8ρ*. The text does not say this. It is immediate.
 - *Continuity:* the set ρ < r is open to the past by upper semicontinuity, and the estimate ρ ≤ r/2 holds at the end of the interval. Correct.

3.3 **Proposition 1. CORRECT.** (4.1) to (4.7) checked. The weight b(w,v₁)/b(u,v₁) ≤ C(S_w/S)^{2ε} is used at the same label, so no constant of the data enters the integral. The label length of W is at most Cρ*^{1−2ε}, and the weight costs ρ*^{−2ε}. This gives ρ*^{1−4ε} for Lipschitz j and ρ*^{β(1−2ε)−2ε} for Hölder j. One missing remark: the labels W lie near V at u_i. This follows from r^q ≥ x_i^q − x_b^q.

3.4 **Section 5.2. CORRECT.**
 - *Region.* Each ray v < V reaches a regular center before O. So each closed triangle with outer ray v₁ < V is regular, also past u*. Its size in units of ρ* is arbitrary, since x(u_i)/ρ* → ∞. The bounds of NOLIMIT.md 3.1, 3.3 are universal in each triangle. On a fixed compact set of r > 0 the constants depend only on ratios of radii. So the diagonal limit exists for all u ≤ u*, 0 < r < ∞.
 - *Mass.* m(u*,1) = ε/2 passes to the limit, because m converges locally uniformly at r > 0. Finiteness is not assumed at this point. It is proved in 5.3 and 5.4.
 - *Data constants.* They enter only the last term of (4.6), which tends to 0 before the limit is taken. So all constants in 𝒮 are universal, except C_Λ.

3.5 **Proposition 2. CORRECT.** (5.1) is exact. For the step from u to w₁ I get, with ρ̂ = 4RU²/ε,
 ∫₈^{ρ̂}ε^{3/2}s^{−1/2}(ρ̂/s)^{2ε}ds + (RU²)^{3/2}∫_{ρ̂}^∞s^{−2}ds ≤ Cε√R·U.
 If ρ̂ < 8 the first part is absent and the second has the same bound. Before w₁ the radii in W are at least (4^q−1)^{1/q}R, about 3R, at w₁. The base-cone estimates then hold with N(R) in place of ε and with universal constants. The boundary term tends to 0 by (L3), since 2ε < 1/2. The absorption is allowed because N ≤ ε is finite.

3.6 **Section 5.4. CORRECT.** k = 0 follows from (rφ)_r = j → k and φ → 0. The Gronwall argument from r = ∞ gives bounds for j that do not depend on the ray.

3.7 **Section 6. CORRECT.** The three points of the task:
 - *Constant mass ⇒ static outside.* The text shows more than a statement on the news. Constant M gives a vanishing flux of (rφ_x)² at infinity on bounded time intervals, so A = lim rφ is constant. Then φ, m, j solve the integral system (6.2) from r = ∞, in which time does not appear. The difference D is finite by (5.2), and D ≤ (C/R₁)D. This uses that each ray in 𝒮′ goes back to r = ∞, which holds since s covers ℝ.
 - *Inward uniqueness.* In 1+1 dimensions the characteristic problem is well posed in each of the four quadrants. The step solves toward smaller r from an outgoing and an ingoing edge that both lie in r ≥ R′. With r > 0 and F ≥ g_* the system is Lipschitz. So uniqueness holds at every field strength. The step length does not depend on s. The static region is closed, because the static functions stay finite at each positive radius where F ≥ g_*.
 - *Static ⇒ zero.* The Janis–Newman–Winicour (Wyman) solutions with ADM mass M > 0 and scalar charge are static, and **their Misner–Sharp mass becomes negative at a positive radius.** From (log abs(Q))_r = −1/(rF) and 0 < F ≤ 1, abs(Q) ≥ c/r inward, so ∫FQ²dr diverges. `checks.py` part 3 integrates 12 members inward: m = 0 at positive r in all of them. The limit solution has m ≥ 0 at all r > 0, since the approximants have regular centers. So m ≥ 0 excludes this family. Q = 0 is Schwarzschild, which violates μ ≤ 1−g_*. Both conditions are necessary, and both are available.

3.8 **Hölder version. CORRECT WITH REPAIR.** (i) Choose ε = min(1/100, β/8, ε_*²) first, where ε_* is the absolute constant of Theorem 23. Then choose ω₀. (ii) The 1991 criterion is quoted for C¹ solutions. In this class one must pass to smooth approximants on compact regular regions. I expect no difficulty. The text does not mention it. (iii) Regularity is needed only on a left neighborhood of V. Elsewhere data in X are sufficient. With β = 1 this gives a sharper form of the C¹ theorem: **j Lipschitz to the left of V is sufficient**, with Theorem 23 for the recurrence.

3.9 **Recurrence input.** I derived (27.2) again and checked the maximum argument of 27.3 and the threshold 3U − 3log(1−U) < 1. Correct. For a first singular point of data that are not incomplete one uses the local form: small variation on one cone gives a regular triangle beyond O. ES 8.1 says this.

3.10 **Proposition 3. CORRECT**, given DRIFT.md Theorem 1. From (3.4) there, abs(∂_σj) ≤ Ce^{D}(1+D)^{1/2}. The exponent 2D − (1−4ε)·lag tends to −∞ if lag ≥ n(1+D). No recurrence is needed here.

3.11 **Section 7.3** (rough cascades) is correct as a contrapositive. It gives no example.

## 4. EXIT_ECHO Theorems 1 and 2, and the comparison

4.1 **Theorem 1. CORRECT.**
 - *Step 1.* The radii double, so the displacements form a geometric sum ≤ CK(max ρ_*)^{1−ε}R^ε = o(r_C). The change of the time normalization between r = R and r = 2ρ_*(y) costs (2ρ_*/R)^ε, and the factor R^ε in the window compensates it. Then K → ∞ slowly.
 - *Step 2.* The compactness is elementary: h is Lipschitz for r > 2, and (3.1) with a ≤ A propagates bounds inward. It needs neither the 1991 criterion nor NODUST.md. w converges, because the contribution from the far end is ≤ ε(r/L)^{1−2ε}.
 - *Steps 3 to 7.* The weighted estimate closes. D ≤ (½+C/r)D is correct: each of δθ, δζ is integrated against r^{−2}d log r, which gives ½. Constant mass also excludes outgoing dust in the second limit. M_− = 0 gives M(u) ≤ 0 for all u, so the first limit is flat, including w. This contradicts q = ε at r = 1.

4.2 **Theorem 2. CORRECT.** With a_C ≤ ½, (H3) holds with c = ½, C₀ = 0, so the collar bounds are universal and two derivatives of θ are sufficient. a = 0 in the limit gives θ = 0 by a_σ = (1+a)(θ²−a). Step 4 closes, because w loses e^{−(1−2a)} per unit of −log r and 𝒮 is cubic. The passage to a universal a_* is correct: steps 1 to 3 for the sequence, 4 and 5 for one member.

4.3 **Do the two versions agree?**

| | ES Theorem 1 | EE Theorem 2 |
|---|---|---|
| data | j in C¹; also j Hölder to the left of V, with ω₀(β) | smooth |
| conclusion | limsup μ_C ≥ ω₀ | limsup a_C ≥ a_*; the same statement, since a = μ/(1−μ) |
| no fine structure comes in | L² oscillation of j on rays that avoid all earlier cores | pointwise smallness of w at scale r_C, from the collar theorem |
| recurrence of cores | Theorem 27 or 23 | not needed; decay of w and the 1993 theorem |
| inputs | NOLIMIT.md 3.1, 3.3, 3.4; NODUST.md; 1991 criterion; Theorem 27 (so local AC theory) | NOLIMIT.md 3.1; LIMITS.md Theorem 1 (so the 1991 criterion); 1993 theorem |

 - For smooth data they agree. The final rigidity step is the same idea. The first halves are different proofs.
 - Common inputs: **NOLIMIT.md 3.1 and the 1991 criterion.** An error there affects both. I derived 3.1 again (all five steps, including A₀ < 35) and found it correct.
 - **Better text:** ES for the statement and its generality. EE for the reader who needs smooth data only: it is shorter, has pointwise control, and uses fewer unrefereed inputs. I recommend a paper with EE Theorem 1 and 2 as the main proof and the ES argument as the extension to low regularity.

4.4 **Inputs that I checked again.** NOLIMIT.md 3.1: correct. NOLIMIT.md 3.4, the products: correct. NODUST.md 3.2 to 3.4: correct. LIMITS.md Theorem 1: correct (REVIEW_SIX.md agrees). *Not checked:* the 1991 and 1993 theorems, arXiv:2612.33501.

## 5. EXIT_ECHO Theorems 3 to 6

5.1 **Lemma 2.1. CORRECT.** On C, ½ḡ_x = (g−ḡ)/(2x) = β, and βdT = a dt. So W has the factor exp((κ−j(1−κ))T) on C, up to constants. *At the center* (the author's point 10.4): β = O(x), and the average ψ̄ gains one derivative with a factor 1/x. The product βψ̄ gains one derivative, continuous up to x = 0. The other two terms are better. So N is compact on C^j. All rays in [0,X] tend to C backward in time, by (B1), (B2). **No property of solution 1 is used**: its computer-assisted nontrapping step is replaced by this one-dimensional statement.
 - "Smooth echoing" must include: smooth on a neighborhood of C, κ < 1, and a regular center. The text assumes this.

5.2 **Theorem 3: (2.5) is false in general.**
 - *First failing line.* Proof step 1: the section changes H−H′ by "O(ε)‖H−H′‖". The hypothesis permits ‖H−H′‖ up to ε₀, with ε much smaller. Then H and H′ can have different phases. The error is O((ε+‖H−H′‖)‖H−H′‖).
 - *Counterexample to the inference.* Take H = 𝔅(0), H′ = 𝔅(τ). Both orbits stay on 𝓜, so ε = 0 is allowed. (2.5) then says P_u(𝔅(0)−𝔅(τ)) = 0 exactly, for all small τ. But 𝔅(τ)−𝔅(0) = τ∂_T𝔅 + ½τ²∂_T²𝔅 + …, and nothing makes P_u∂_T²𝔅 vanish. In the model r′ = r−1, ϑ′ = 1 with the unstable orbit r = 1, the left side is 1−cos τ. This model has all properties used in the proof. (I did not compute P_u∂_T²𝔅 for a real echoing solution.)
 - *Repair.* Replace (2.5) by
 (5.1) abs(P_u(H−H′)) ≤ L(ε + ‖H−H′‖_{X^{k−1}})‖H−H′‖_{X^{k−1}},
 or assume ‖H−H′‖ ≤ ε. After the section both orbits are Cε-close to one fixed point, and the cone argument applies as written.
 - The non-symmetric theorem does not have this error: there both orbits are ε-close to one fixed point.
 - I checked the cone argument with the two norms: with M = (stable part)_{k−2} + η‖D‖_{k−1}, first η small, then ε ≪ η, the inequality abs(a_n) > M_n persists, and a_n grows like (3r)ⁿ with r = ρ_c^{n₀} > 1. Correct without decay of the orbits.
 - The threshold k > κ/(1−κ)+2 is correct for this proof: one derivative for the difference and one for the quasilinear speed. For solution 1 it gives k ≥ 3.

5.3 **Theorem 4. CORRECT.**
 - *From weak to C^k near C:* the collar bounds of LIMITS.md are uniform, so weak limits are C^{m−2} limits there. (H3) follows from the hypothesis, because all limits are phases of one 𝔅 with κ < 1.
 - *Outside C:* equal jets on C, then the weighted estimate with κ − p(1−κ) < 0 for all t in ℝ. Smoothness across C is essential here.
 - *ηr_C ≤ r:* propagation from the collar in bounded time.
 - *Center:* EE Theorem 1 with R = δr_C. In Bondi coordinates ½ḡ ≥ ½, so for x < δ the backward ray moves outward and leaves r < δr_C after a time of order δ. So entry is late. Then w = O(r/r_C), and higher derivatives follow.
 - *Higher derivatives at r = 0:* the coefficients (3μ−Q²)Q/r² and μ/r² are smooth functions of averages of J. "Bounded coefficients" is right, but the text should say this.

5.4 **Theorem 5. CORRECT** with (5.1).
 - *Closed piece.* The tube bound prevents breakdown before the limit u_*. The C^k bound passes to a smooth limit. u_* is unique, since a solution in the tube is singular there.
 - *Empty interior.* The difference is pV̂ + s·x∂_x𝔅 with p, s → 0. The additional quadratic term from (5.1) is o(abs(p)+abs(s)). So the contradiction stands. The constant c depends on the phase at time q. The phases form a compact set, so this is harmless, but it must be said.
 - *Role of the physical growing mode.* E_tr only shifts u_*. A second direction Y in E_u, independent of E_tr, is necessary. A complex pair or a Jordan block is allowed. A neutral mode (abs(z) = 1) is not sufficient.
 - *Existence.* The theorem is empty for a 𝔅 that does not exist. For solution 1, existence is published. The growing mode is an unrefereed input.
 - *Why meager:* the pieces are indexed by 𝔅 (countable subcover by Lindelöf), k, q, j. The entry time of the tube is not bounded on 𝓝, so the pieces can accumulate everywhere. Each piece is nowhere dense. The union need not be. For Theorem F′ meager is sufficient.
 - *Lemma 6.1:* correct. The annihilator argument at r = 0 uses that the evolution is a multiplication and a change of variable plus an operator that gains a derivative.

5.5 **What Theorem 5 does not give.** It does not show that data near a given h₀ leave P_R. The author says so. So Theorem 5 is **not** a step of the exit lemma for one datum.

5.6 **Theorem 6. CORRECT WITH REPAIR**, as an implication. (U₊) must require the trapped sphere on an outgoing cone with a *regular center*, before the first singular label. "In the development of its data" also permits spheres on later cones. Those do not remove h_p from P. The proof uses the stronger form.

5.7 **Section 7.** The logical point of 7.1 is right: density in X says nothing about a ball in C^k, because the perturbations of Theorem 20 have size h^{−k} in C^k. The equality of the two thresholds in 7.3 is right: Theorem C (i) requires 1−κ ≥ 1/(k+1), that is k ≥ κ/(1−κ), and the essential spectrum is inside the unit circle for j > κ/(1−κ). The example k² = 1/3 shows that an interior argument alone cannot succeed; its spectrum is numerical.

5.8 **Theorem F′. CORRECT** given its inputs. The gap table 9.1 needs one more line of proof, not a new case: κ < 1 for echoing limits of data in alternative (2) follows from b(t) ≥ t/(k+1) − C log t at record times.

## 6. Scripts

- `exit_small/identities.py`: runs in 0.5 s, all identities hold. It checks algebra only, not the estimates.
- `exit_echo/ss_spectrum.py`: reproduces the log. k² = 1/3: next exponent −1.33 at N = 52 (−1.10 at N = 28). The start 0.5761 diverges at all three N. The start 0.6969 converges to its state only at N = 28; N = 40 and 52 end at 1.0726 and 0.9576, with no agreement between grids, so these are not solutions to be used. The start 0.7656 ends at the state 0.6969 at all three N. This is where the three-grid values 1.242 and 0.669 come from. EE Section 12 mentions only the failures for 0.5761 and 0.7656; it should also mention those for 0.6969. The quoted exponents are not affected.
- `exit_echo/extra.py`: reproduces 1.064 for k² = 0.5761 at three resolutions, and the static profiles.
- None of these runs supports claim A directly. Claim A is an analytic result.

## 7. The strongest statements that I would sign

"Sign" means: I find the proof correct if the named inputs are correct.

- **7.1** Let j = ∂_r(rφ) be C¹ on the initial cone, vertex included. There is a universal ω₀ > 0 with limsup μ_C ≥ ω₀ at every first singular central point. ω₀ ≤ 1/4. *Inputs:* 1991 trapping criterion; NOLIMIT.md 3.1, 3.4; NODUST.md Theorem 2; Theorem 27, with local AC theory (arXiv:2612.33501, Appendix A). *For smooth data also from:* NOLIMIT.md 3.1; LIMITS.md Theorem 1; the 1991 criterion; the 1993 small variation theorem.
- **7.2** The same with ω₀(β), if j is Hölder of order β on a left neighborhood of V. Necessarily ω₀(β) ≤ β/(1+2β) for β < 1/2. *Additional input:* Theorem 23, and the 1991 criterion in this class.
- **7.3** EE Theorem 1 as stated. *Input:* NOLIMIT.md 3.1 only.
- **7.4** ES Theorem 2 in the form 6.7: an eternal limit with μ ≤ ε for r ≥ 1 and no incoming radiation is flat.
- **7.5** EE Theorem 3 with (5.1), and the Addendum. No external input.
- **7.6** EE Theorem 4. *Inputs:* 7.3; LIMITS.md Theorems 1, 2.
- **7.7** EE Theorem 5. *Inputs:* 7.5, 7.6, continuous dependence. For solution 1 also the unrefereed growing mode.
- **7.8** EE Theorem F′. *Inputs:* those of SYNTHESIS.md Theorem F, and 7.1, 7.7.

## 8. How well is claim A supported?

8.1 **My judgment:** claim A is established at the level of this project, for smooth data and for j in C¹. "Established" means: two different proofs, one adversarial reading without a failing line, and agreement with all known examples. It does not mean refereed by a specialist, and it was not checked in Lean.

8.2 **Ranking of the unrefereed results of the project that I read here,** best supported first. A result cannot rank above its necessary inputs.
 1. NOLIMIT.md 3.1 (short, elementary, also in a preprint).
 2. EE Theorem 1 (one input, elementary compactness).
 3. NODUST.md Theorems 1, 2; LIMITS.md Theorem 1.
 4. **Claim A for smooth data** (two proofs), then for j in C¹ (one proof).
 5. EE Theorem 3 repaired, Theorem 4; ES Proposition 3; claim A for Hölder data.
 6. EE Theorem 5 as an abstract statement.
 7. Theorem F and Theorem F′ in full (long chains of inputs).
 8. EE Theorem 5 for solution 1, because of the growing mode input. EE Theorem 6 and Proposition 7 are conditional.

 Claim A is better supported than SYNTHESIS.md Theorem F, and better than every statement that uses the amplitude ordering.

8.3 *What would reduce the risk most:* a specialist's check of how the 1991 criterion is quoted and used (LIMITS.md 2.2 and Lemma 1), and a Lean or independent check of EE Theorem 1.
8.4 *Prior work.* Neither report made a complete search, and I made none. No novelty statement should be made now.

## 9. What remains of smooth spherical weak cosmic censorship

9.1 It is **not** proved. The case "mass ratio on the past cone tends to 0" is closed. In alternative (2) of Theorem F the solution now has a_C ≥ const > 0 again and again, with a nonflat limit.
9.2 Outside a meager set the remaining data are interior points of some P_R, with one of these:
 - all limits are phases of one smooth echoing solution that has **no** growing mode (stable or neutral);
 - the limits are not phases of one echoing solution: cycles, quasi-periodic, or irregular histories;
 - the blueshift gap holds at record times but not at all late times, so no uniform collar exists between them.
9.3 The exit lemma is open in all three cases. For echoing limits with a growing mode it is needed only for a "nowhere dense" statement, and there it is conditional on (U₊).
9.4 The missing estimate is unchanged: a lower bound for the growth of one interior perturbation, uniform in time, without a known limit. Claim A gives no information on it.

## 10. Corrections to make

| file, place | change |
|---|---|
| ES 1.1, 5.1, 8.1 | "C¹ data" → "data with j = ∂_r(rφ) (equivalently f = rφ_v) in C¹, vertex included". Add that φ in C¹ is not sufficient, by the example in PRIOR_WORK_5.md 1.2 |
| ES 1.10 | insert "smooth" |
| ES 3.3 | add the start of the continuity argument, ρ(u_b) ≤ 2.1ρ* |
| ES 8.2 | ε = min(1/100, β/8, ε_*²) before ω₀; remark on the 1991 criterion |
| EE (2.5) | factor ε + ‖H−H′‖; adjust proof step 1 and Theorem 5 step 3 |
| EE 5.2 step 4 | reason for bounded coefficients at r = 0 |
| EE 6.2 step 3 | c is uniform over the compact set of phases |
| EE 6.3 (U₊) | trapped sphere on a cone with a regular center |
| all summaries | 0.386 to 0.824 are means of μ/(1−μ), not of 2m/r |

## 11. Not checked

The 1991 and 1993 theorems, arXiv:2612.33501, Theorem 20.4, SYNTHESIS.md Theorem C, SHARP2.md Theorem 1 (REVIEW_SIX.md calls it correct), the growing mode of solution 1, EE Theorem 8. DRIFT.md Theorem 1 was read, not derived again.

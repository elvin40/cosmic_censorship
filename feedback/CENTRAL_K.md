# The central blueshift response at a naked echoing solution (2026-12-30)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ, regular center. One author, one session, no second reader. Scripts and logs: `central_k/`.
Labels: PROVED (argument here, from the named inputs; not refereed), CONDITIONAL (statement named), NUMERICAL (double precision, no error bounds), CITED, OPEN, REFUTED.
Notation of AMPLITUDE.md ("AM"), EXIT_ECHO.md ("EE"), GROWTH_B.md ("GB"). Z = echoing solution, smooth at its past cone C, period P in T, κ = mean of a on C, e = κ/(1−κ). K̇[p] = derivative of K at fixed labels for the perturbation p of the data. K̇_c = its value at the center. "Symmetry modes": ∂_TZ (rate 0), E_tr = change of u_* (rate 1). N = number of other growing modes. V−y ~ e^{−(1−κ)T}.

## 1. Results

| no. | statement | label |
|---|---|---|
| 1.1 | The unproved line, in the strong form (E_lin) and in the weak form (W) of 3.1, **is not proved**. | OPEN |
| 1.2 | The reduction in AM (Lemma 1, Theorem 1) was checked line by line. No error in the logic. Three points were not written there (3.3). | checked |
| 1.3 | **Theorem A.** The weak form is not a simpler statement. "Some smooth perturbation changes K by more than O(1/(V−y))" is, up to the borderline rate, **the same statement** as "Z has a non-symmetry mode with rate greater than 1−κ". So it is N ≥ 1, plus a lower bound of the rate. | PROVED (3.4), for K̇ on labels up to C; at the center only, one direction |
| 1.4 | The perturbations with K̇ = O(1/(V−y)) are exactly the sum of the symmetry modes, the modes with rate at most 1−κ, and the decaying part. This set is closed and has finite codimension. If one smooth perturbation works, then an open dense set works. The amplitude is not special for the weak form. | PROVED (3.5) |
| 1.5 | Route (a), shift of V or change of the logarithmic scale: gives no contradiction. At K = 1/3 the amplitude derivative of V is nonzero (−0.135 V), K̇_c (V−y) has a nonzero limit, and N = 0. | REFUTED as a method (4.1) |
| 1.6 | Route (b), analytic dependence on s, dispersal at small s, trapping at large s: a line in the **same** model satisfies all these inputs, contains an open interval of data with one attracting limit (K = 1/3), and has no contradiction. The sigma model has the same with a naked limit. | REFUTED as a method (4.2) |
| 1.7 | Method of arXiv:2612.15843: does not give the line in 3+1. If N = 0, its step "a lower amplitude on a late cone removes the singularity" is false for amplitudes 1−ε, ε ≤ ε₀. | PROVED (2.2), input EE Addendum |
| 1.8 | **Theorem B.** The weak form is true at every smooth self-similar state with K ≠ 0, 1/3, and at every smooth echoing solution that stays C^k-close to one of them. | PROVED, computer-assisted input (4.4). These states are not known to include a naked one |
| 1.9 | Solutions 1, 2, 3: K̇_c(V−y) for the amplitude perturbation is not bounded. It grows from order 1 to 10¹², 10³³, 10⁶⁹, with one sign, at the rates 2.6741, 2.8774, 3.0925. Two resolutions agree to 0.5 %, 1.3 %, 7 %. | NUMERICAL (5) |
| 1.10 | Control K = 1/3: K̇_c(V−y) → 0.1352. Prediction of Lemma 1: −V̇e = 0.135. | NUMERICAL (5) |
| 1.11 | Counting modes by a deformation from the pure transport equation (which has floor(e)+1 growing rates) does not give N ≥ 1 for κ > 1/2. The modes of solutions 1 to 3 do not come from the transport modes. | REFUTED as a method, NUMERICAL (4.3) |

1.12 **Plain meaning.** AM asked for one disturbance that changes the central blueshift by more than a shift of the singular point does. We show that this request is the same as the original question: does a growing disturbance exist? So the weak form is a restatement and not progress toward a proof. For the three known visible solutions the answer is clearly yes on the computer. The two proposed general arguments also apply to a hidden solution that is stable, so they cannot decide the question.

 **Implication:** the statement N ≥ 1 needs an argument that uses the visible exterior *and* a special property of the scalar field. The strong form (E_lin) is such a property; the weak form is not. **Verdict: bad for the shortcut, neutral for the statement, good for the three known solutions.**

## 2. Prior work

2.1 *Channels:* two web searches, abstract page and text of arXiv:2612.15843 (introduction, the subsection on instability to non-collapse, start of Section 6 with Definition 6.1 and Proposition 6.1; the backward construction in the rest of Section 6 was not read). AM Section 2 lists the earlier channels. This is a short search. I found no theorem "naked and smooth implies unstable under smooth perturbations". Zheng [2605.16235](https://arxiv.org/abs/2605.16235) claims stability of naked C^{1,α} self-similar solutions in a Hölder class (see SZ_CONFLICT.md). Li [2508.07655](https://arxiv.org/abs/2508.07655) treats self-similar solutions only.

2.2 **Cicortas–Rodnianski [2612.15843](https://arxiv.org/abs/2612.15843), 2+1 dimensions, Λ < 0.**
- *Method.* On a cone u = u_ε with |u_ε|^{−2ε} = 4 they put φ_ε = (1−ε)φ. For their solution the mass on late cones tends to the gap value 1 from above. So the new mass is below 1, and the mass gap theorem gives no singularity. Then they solve backwards, where the blueshift is a stabilizing effect.
- *What it uses.* (i) A mass gap. (ii) A background whose mass is exactly at the gap in the limit. So no growth rate is needed, and none is stated.
- *In 3+1.* (i) is absent: Christodoulou's naked examples have arbitrarily small mass ratio on the cone. The nearest substitute is the 1993 theorem (small mass ratio or small variation implies regularity). It needs a change of size one, because the mass ratio of Z has a fixed positive size.
- **Proposition 1 [PROVED; input EE Addendum 2.4].** *Let Z have N = 0 and no neutral mode besides the symmetries. There is ε₀ such that for all cones T and all ε ≤ ε₀ the data (1−ε)Z(T) form a singular point with limit Z.* *Proof.* The phases of Z are a compact set, so ‖εZ(T)‖ ≤ Cε modulo constants. Apply the Addendum. ∎ So the forward step of their method is false for a counterexample Z. To prove it for all Z is again the original question.
- Their backward construction could be useful for a different task: to transfer a perturbation on a late cone to the data cone.

## 3. Exact statement, and check of the reduction

3.1 **Statement.** Z as above, κ < 1. Fix a cone T₀ as data cone and the end X of EE 2.2. Perturbations p are in C^∞([0,X]) modulo constants. No support condition is made, and no size: the statement is linear.
- **(W_c)** *There is p with limsup_{y→V}(V−y)·|K̇_c[p](y)| = ∞.*
- **(W)** *There is p with limsup_{y→V}(V−y)·sup_{y≤v≤V}|K̇[p](y,v)| = ∞.*
- (W_c) implies (W). The statement for all naked Z is the "line". (E_lin) at Z and κ > 1/2 imply (W_c) with p = the amplitude perturbation.

3.2 **How AM uses it.** Lemma 1: if all multipliers except the symmetries satisfy |z| ≤ e^{mP} with m < 1−κ, then K̇[p] = −V̇[p]·𝒟K + O(T^q e^{mT}) and 𝒟K = O(1/(V−y)). So (W) implies a non-symmetry mode with rate ≥ 1−κ > 0, that is N ≥ 1. Nakedness is not used in this step. AM Theorem 2 (𝒟K < 0 at some exterior labels if a₊ < κ) enters only for κ ≤ 1/2, where e^{K} is smaller than 1/(V−y) and the sign in (E_lin) is needed.

3.3 **Check, line by line.**
- *Lemma 1 step 1.* Correct. K differs from the limit pattern K* only by a smooth change of labels and a smooth function of v near V (the part of each ray before the data cone). So 𝒟K = 𝒟K* + O(1) in the compact range. This was not written, and Theorem 1 (b) needs it: at a label with 𝒟K* = 0 one gets exactly −V̇𝒟K = O(1).
- *Step 3.* The displacement d of a ray, divided by e^{−T}, solves d_T + (x−½ḡ)d_x = (1−½ḡ_x)d − ½δḡ. On smooth functions the homogeneous rates are (1−κ) − j(1−κ), j = 0, 1, …. For a source of rate m the solution is the j = 0 part plus O(T^qe^{max(m,0)T}). For m < 1−κ this is the claim. For m = 1−κ there can be one factor T. So the borderline rate must stay in the conclusion ("at least 1−κ").
- *Theorem 1.* (a) and (b) are correct. In (a) the hypothesis can be replaced by (W), and then κ > 1/2 is not needed.
- *Theorem 2.* The scaling exponent is correct for κ < 1. It uses uniform limits at the future cone, as stated there.
- *Overstatement in AM 1.4 and 7.4.1.* "The missing statement follows from one inequality" is true. But the weak form is not a reduction, by Theorem A.

3.4 **Theorem A [PROVED; inputs EE Lemma 2.1, AM Lemma 1].**
*(i) (W) implies that Z has a non-symmetry mode with rate ≥ 1−κ. (ii) Let φ_v ≠ 0 on a dense subset of the interior of C (true if Z is real analytic). If Z has a non-symmetry mode with rate > 1−κ, then (W) holds, and p can be taken as this mode.*
*Proof.* (i) is 3.2. (ii)
1. Let p = Re(e^{λT}q(T,x)), q periodic (use a leading vector for a Jordan block), Re λ > 1−κ. The homogeneous rates of d on smooth functions are at most 1−κ, and those of K̇ are at most 0. So there is no resonance, and
 K̇[p] = Re(e^{λT}ρ(T,x)) + O(e^{(1−κ)T}), ρ periodic and smooth.
2. If (W) fails for p, then ρ ≡ 0 on [0,x_C]. Consider the mode for all T in ℝ, with labels normalized at T = −∞, so that K̇ = Re(e^{λT}ρ) = 0. Then ∂_vṙ = 0 at fixed labels. ṙ = 0 at v = y, so ṙ ≡ 0.
3. The equation Ω² = −4(r r_{yv} + r_yr_v) gives Ω̇ = 0. The two constraint equations r_vv − r_v∂_v log Ω² = −rφ_v² and its y-analog give φ_vφ̇_v = 0 and φ_yφ̇_y = 0. By density and continuity φ̇_v = 0. So φ̇ is a function of y. It is regular at the center and solves the linearized wave equation, r_vφ̇_y = 0. So φ̇ is constant.
4. So the perturbed solution is the same geometry and field, up to a constant, as a function of the labels. Central proper time is u = ∫e^{−K_c}dy + constant. So at fixed (u,r) the perturbation is a translation of u plus a constant: a multiple of E_tr. Contradiction. ∎
- *Check with E_tr itself:* its rate is 1 > 1−κ, but its ρ is zero, and K̇ = O(e^{(1−κ)T}). This is the only mode of rate above 1−κ with this property.
- *At the center only.* ρ(T,0) ≡ 0 means that the mode does not change the arrival times of the rays at the center. I did not prove that this implies ρ ≡ 0. So "mode ⇒ (W_c)" is OPEN in general. For the modes that dominate in Section 5 it is true numerically.

3.5 **Corollary [PROVED].** Let Z satisfy the density condition of 3.4 and let no mode have rate exactly 1−κ. The set of p for which (W) fails is the kernel of finitely many continuous functionals, the left eigenvectors of the modes with rate > 1−κ. (Take the part of largest rate; its ρ is zero only for multiples of E_tr, by 3.4.) So (W) fails for all p, or it holds for an open dense set of p. ∎

3.6 **What is weaker and what is stronger.**
- (E_lin) with κ > 1/2 ⇒ (W_c) ⇒ (W) ⇒ N ≥ 1.
- N ≥ 1 does not imply (W): modes with rate in (0, 1−κ] are not seen. All known growing modes at solutions 1 to 3 have rates above 1−κ (smallest: 0.71 against 0.23, solution 3).
- **Necessity [CONDITIONAL, EE 7.4].** A naked Z with N = 0, no neutral modes, and a stable exterior would make smooth weak censorship false. So "N ≥ 1 for all naked smooth Z" cannot be avoided in any proof of the smooth statement.

## 4. Proof attempts

4.1 **Route (a): classify, then use the shift.** The classification is 3.5. If N = 0 (no neutral modes), then for the amplitude data on the cone T₀
 A(T₀) = α(T₀)E_tr + β(T₀)∂_TZ + decaying part, with α′ = α − ⟨ℓ_tr,𝒮⟩, β′ = −⟨ℓ₀,𝒮⟩ (left eigenvectors ℓ_tr, ℓ₀; 𝒮 the mass response of AM 3.1).
- So α = ∫₀^∞e^{−σ}⟨ℓ_tr,𝒮⟩dσ, and the mean of ⟨ℓ₀,𝒮⟩ over a period is zero. Both hold for **every** Z, with or without other modes, since each spectral component satisfies its own equation [PROVED].
- The derivative of the singular time is α. The derivative of the phase, so of the logarithmic scale, is β. A nonzero value of either is a combination of symmetry modes. It is permitted when N = 0.
- P, κ, and the mass profile are constant on the set of data that converge to Z. So their amplitude derivative is zero, and nothing is contradicted. "K̇_c grows like log" is smaller than 1/(V−y), not larger; the comparison in the task text has the opposite order. Only a change that is larger than any shift is useful.
- **Control:** K = 1/3 satisfies all of this, with V̇ = −0.135 V and N = 0. **First failing step:** any contradiction from α ≠ 0 or β ≠ 0.

4.2 **Route (b): analytic dependence along s·h.** Suppose N = 0 and no neutral modes. The set I of s with limit Z is open (Addendum), and V(s) is C¹ there. Is there an analytic quantity that must be constant on I and is not constant on the line?
- *Quantities attached to the limit* (P, κ, profile, count of modes) are constant on I but are not defined outside I. They are limits y → V(s) of analytic functions of s. The domain of analyticity shrinks with V(s) − y, so there is no continuation across the end of I.
- *Quantities defined on the whole line* (K_c(y;s), r, m at fixed labels, for y < V(s)) are analytic there (ANALYTIC.md) but have no reason to be constant on I.
- **Proposition 2 [PROVED; inputs GB 4.3, Christodoulou 1986 and 1991 (small data disperse, large data trap)].** *There are smooth data h and an open interval I ∋ 1 with: s·h disperses for small s; for s in I the first singular point has the same smooth limit K = 1/3, with N = 0. So the hypotheses of route (b), without nakedness, are consistent.* *Proof.* GB 4.3 gives a nonempty open set of such data in C^k. Take h in it. ∎
- So no quantity of the required type can be derived from analyticity, dispersal, and trapping only. With nakedness added, the sigma model at small coupling (n = 0, PARITY.md 5) satisfies all soft inputs: N = 0 (numerical, proof outlined there), naked, weak data disperse, strong data trap [CITED]. **First failing step:** existence of the quantity. A proof on this route must use nakedness and a property that the sigma model does not have.

4.3 **Route (c1): deformation from the transport equation.** On smooth functions the transport part of the linearized flow has exactly the rates κ − j(1−κ), j ≥ 0. So it has floor(e)+1 positive ones (e not an integer), at least two if κ > 1/2. The self-similar states K_n have N = n = floor(e) for all computed n. If the count were preserved when the nonlocal terms are turned on, κ > 1/2 would give N ≥ 1.
- **It is not preserved** [NUMERICAL, `homotopy.py`, L_τ = transport + τ·(nonlocal part), two grids]. For solution 1 the growing mode has rates 1.03, 1.69, 2.20, 2.67 at τ = ¼, ½, ¾, 1. Its half-period multiplier is negative for all τ. All transport multipliers are positive. So it enters through negative multipliers, and is not a continuation of a transport mode. The positive multiplier e^{κH} goes to the constant (rate 0) at τ = 1. Solutions 2 and 3 show the same.
- Index theory gives no bound: S − z has index zero on each C^j with j above the threshold.

4.4 **Route (c2): neighborhoods of self-similar states. Theorem B [PROVED; computer-assisted input AMPLITUDE_CONE.md 1.6].** *(i) (W) holds at every smooth self-similar state with K ≠ 0, 1/3. (ii) For each such state 𝔅 there is ε(𝔅) > 0 such that each smooth echoing Z whose orbit stays within ε of 𝔅 in C^k (modulo constants, k−2 > e) satisfies (W), if φ_v ≠ 0 on a dense set.*
*Proof.* (i) There is a real rate 1 < λ < 2. λ > 1−K, and it is not the rate of a symmetry. On these states φ_v is analytic and not zero. Use 3.4. (ii) Let E^u be the sum of the modes of 𝔅 with rates above 1+δ, where δ is chosen so that no rate has real part 1+δ and 1+δ < λ. The linearized flow along Z over a fixed time n₀ is close to that of 𝔅 as a map C^{k−1} → C^{k−2}, with the bound (b) of EE 2.4 in the higher norm. So the cone of GB Lemma 4 around E^u is invariant, and vectors in it grow at least at the rate 1+δ. So S for Z has spectral radius above e^P. The essential part is below 1, so this is an eigenvalue, not a symmetry, with rate > 1 > 1−κ. ∎
- *Limit of use.* The self-similar states K_n are trapped outside C. Solutions 1, 2, 3 are not near them. So this theorem covers no known naked solution.

4.5 **A weaker sign condition [PROVED].** Let N = 0 without neutral modes, and let 𝒟K* take both signs on regular labels (true at the center for solutions 1 to 3, and outside C if a₊ < κ, AM Theorem 2). Then for every p with V̇[p] ≠ 0 there is c > 0 and labels y_n → V with K̇[p] ≤ −c/(V−y_n). *Proof.* AM Lemma 1 at the copies of a label where V̇𝒟K* > 0. ∎
- So N ≥ 1, or a neutral mode exists, if one p with V̇[p] ≠ 0 satisfies K̇[p] ≥ −o(1/(V−y)) on such labels. This asks less than (E_lin), which needs K̇ ≥ c e^K. It holds for each κ < 1.
- K = 1/3 is excluded by the sign of 𝒟K* (it has one sign). The sigma model at n = 0 is excluded only by the inequality for K̇, not by a hypothesis on Z. So this is where a scalar-field property must enter.
- I found no perturbation for which this one-sided bound can be proved. The obstacle is AM 4.5: the scattering term in ∂_y K̇ has no sign.

## 5. Numerical test (`lin.py`)

5.1 *Method.* Linearized flow at fixed (u,r) along the stored periodic solution, on polynomials in x = r/r_C. The displacement d of labeled rays is evolved with it, and K̇_c = −∂_xd at the center. K_c and V−y come from the same rays; the end of V−y uses the exact factor e^{−(1−κ)H} per half period H. The run never leaves Z, so the range is not limited by tuning. This is independent of the nonlinear code used in AM 5.2. L = log((V−y₀)/(V−y)).

| solution (nodes) | V−y, first to last | K̇_c(V−y), amplitude | K̇_c/L at the end | measured slope of K_c, and e | rate of K̇_c | two grids |
|---|---|---|---|---|---|---|
| 1 (48, 64) | 2 to 1.4e−3 | 0.95 (first quarter period) to 1.0e12 | 1.0e14 | 0.6309, 0.6290 | 2.6741, 2.6741 | 0.5 % |
| 2 (72, 104) | 2 to 2.2e−4 | 40 to 1.6e33 | 8e35 | 1.9504, 1.9500 | 2.8774, 2.8774 | 1.3 % |
| 3 (96, 128) | 2 to 2.2e−5 | 4.6e5 (first period) to 2.3e69 | 9e72 | 3.3045, 3.3044 | 3.0921, 3.0925 | 7 % |
| **K = 1/3** (24, 32) | 2 to 8.8e−5 | tends to **0.1353, 0.1352** | 153 | 0.4995, 0.5000 | (1−κ) | 7e−4 |

- For solutions 1 to 3, K̇_c has one sign over at least the last three half periods, and it grows like (V−y)^{−λ/(1−κ)}, λ the largest rate. So it is larger than 1/(V−y) and larger than each power of the logarithm.
- A generic smooth perturbation, x²exp(−8(x−½)²), shows the same growth in the three cases, with a coefficient about 15 (solution 1), 45 (2), and 1800 (3) times smaller, and with the other sign for solution 3. This agrees with 3.5.
- Control: the limit 0.1352 is −V̇e with V̇ = −0.135·2 (here V = 2) and e = ½. K̇_c/L still diverges. **So a comparison with the logarithm does not separate the control; only the comparison with 1/(V−y) does.** The generic perturbation gives −0.0083, also finite.

5.2 *An independent test field on Z* (`homotopy.py`, row "test"): rates 0 and 0, namely the constant and φ_Z itself. For solution 1 I see no growing smooth mode of the test field; for K = 1/3 the list 0, 0, −4/3, −4/3 agrees with GB 4.1. So for solution 1 the growth comes from the mass response, not from propagation on the fixed background. For solutions 2 and 3 grid artifacts reach rates near 0.8 and 1.0, so only rates above these are excluded. NUMERICAL.
- *Artifacts.* The complex pairs in `homotopy.log` move with the grid. They are not modes.

## 6. Controls

| step | K = 1/3 | sigma model, n = 0, small coupling |
|---|---|---|
| Theorem A | consistent: N = 0, (W) fails, K̇(V−y) bounded | the analog says the same: N = 0, no growth above the shift. Step 3 of the proof changes there (the field enters the equations directly) |
| (E_lin) ⇒ (W), κ > 1/2 | excluded: κ = 1/3 | excluded: κ = 0 |
| (E_lin) and nakedness, κ ≤ 1/2 | excluded: 𝒟K > 0 at all labels, trapped exterior | excluded: e^K is bounded, so (E_lin) says nothing |
| route (a) | **not** excluded, so the route fails | not excluded |
| route (b) | excluded only by "naked" | **not** excluded, so the route fails |
| Theorem B | excluded: no rate above 1 | not applicable |
| 4.5 | excluded: one sign of 𝒟K* | not excluded by a hypothesis on Z; the bound on K̇ must fail or 𝒟K* has one sign (not computed) |

## 7. Strongest theorem, first unproved line, consequence for genericity

7.1 **Strongest statements.** Theorem A (equivalence), Theorem B, and 4.5. For solutions 1 to 3, (W_c) is true numerically with a very large margin. For unknown naked Z nothing unconditional was obtained.

7.2 **First unproved line.** *"Let Z be smooth, echoing, and naked. Then there is a smooth p with V̇[p] ≠ 0 and K̇[p] ≥ −o(1/(V−y)) on labels where 𝒟K* has the sign of V̇[p]."* This, with a₊ < κ or a non-monotone K_c, gives N ≥ 1 or a neutral mode. The form (W) is not listed as a target, since it is the conclusion itself.
- *What must be true:* one-sided control of the scattering term in K̇ along one orbit.
- *What it implies:* N ≥ 1, or a neutral mode, at each naked echoing solution with these properties.

7.3 **Genericity.** If N ≥ 1 were proved for every naked smooth echoing Z, the smooth data whose rescaled interior converges to one such Z would be meager (EE Theorem 5, GB 3.6.2). These limit sets would remain uncovered (GB Theorem 3):
- 7.3.1 limit sets that are not smoothly precompact or have no uniform gap; then mean a_C ≥ 1 for some invariant measure, or a limit without regular center, or with a ray that never came from C;
- 7.3.2 compact limit sets that are not a single periodic orbit: cycles with connecting orbits, quasi-periodic sets, and larger sets. There a *dominated* growing direction on the whole set is needed. N ≥ 1 on each periodic orbit does not give it;
- 7.3.3 compact limit sets with a dominated growing direction of rate λ and topological entropy at least λ;
- 7.3.4 echoing solutions with only neutral modes, if the argument gives 4.5 and not a rate.
 **So smooth generic weak censorship does not follow from this line.**

7.4 **Next steps, best first.**
- 7.4.1 Prove (E_lin) or 4.5 for data on a finite window with certified numerics only for solutions 1 to 3. This gives no general theorem; one certified mode is equivalent and simpler.
- 7.4.2 For a general proof, work on the ordering itself (inequality (F) of ORDER_PROOF.md). It is a scalar-field property, and it excludes the sigma model. Do not work on the weak form.

## 8. Not checked
1. No second reader. Check first: Theorem A step 1 (no resonance, and removal of the j = 0 part), then step 2 (labels normalized at T = −∞ for a mode).
2. The density condition on φ_v is assumed. I did not prove that smooth echoing solutions are analytic.
3. Mode ⇒ (W_c), at the center only, is not proved.
4. Theorem B (ii) uses the cone lemma of GB for a fixed state 𝔅; the constants were not written.
5. Proposition 2 uses small-data dispersal and the open set of GB 4.3 as cited.

## 9. Files (`central_k/`, a few KB)
`lin.py` (Section 5; arguments: solution number, 0 = control; node numbers; time substeps; number of half periods; logs `lin0.log` to `lin3.log`), `homotopy.py` (4.3, 5.2; `homotopy.log`). Run in this folder with `../.venv/bin/python`. No arrays were stored.

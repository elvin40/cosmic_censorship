# Referee report on INEQUALITY.md (2026-12-28)

One referee. Sections 3.3, 3.4, 3.5, and 4.3 contain new arguments of mine. They have no second reader and no machine check.
Notation as in INEQUALITY.md. ‖ẇ‖ = sup over ξ. M = ‖ẇ(0)‖. b(ξ) = (1+ξ)³e^{−ξ}. q = 1 − k², κ = k²/q. Scripts and logs: `review_inequality/`.

## 1. Verdicts

| Claim | Verdict |
|---|---|
| 1. Rate 2⟨a⟩(1 + O(ε²)) under H1–H3 | CORRECT. I found no false step in the rate proof. Three statements around it need repair (3.6). |
| 2. k-family, λ = 2k² + O(k⁴) for all small k | CORRECT AFTER REPAIR. Step 3.11.8 contains a false statement; 4.3 gives a complete argument. The O(k⁴) error is proved, not only the leading term. |
| 3. Rough norms, exponent ⟨a⟩ − α(1−⟨a⟩) | CORRECT as a lower bound for operator norms. It says nothing about a fixed smooth perturbation. For the k-family the threshold exponent is already in Li's Theorem 1.1. |

1.1 The most serious problem is in 3.11.8. The author says that boundedness of ẇ excludes each of the two ingoing solutions separately, with exponents −λ/q and (k²−λ)/q. This is false. The gauge solution lies in the kernel of the map to ẇ. Boundedness of ẇ gives one linear condition, not two, and the exponent −λ/q does not occur (test 6.3). The conclusion survives, but only after a gauge correction.

1.2 Claim 1 is a linear statement about a fixed background. It is not a nonlinear instability theorem.

## 2. Equations and definitions

2.1 **Field equation: CORRECT.** Start from ∂_u h = ḡh_r/2 + (g−ḡ)θ/(2r) and dt = ḡ(r_c)du/(2r_c). At fixed r: ∂ₜh = γh_x + pθ. At fixed x subtract xh_x. The coefficient is (γ−x)/(1−x) = 1 − ρ. This is 2.3.

2.2 **Equation (2.3): CORRECT.** ρ_ξ = ρ − p and θ_ξ = w − e^{−ξ}θ/x give the coefficient 2p − ρ of w. It tends to a on the cone.

2.3 **Identity 6.1: CORRECT.** 1 − ρ(0) = γ(0), and the coefficient 6p − 2ρ is right.

2.4 **What "growth rate" means.**
- The norm is sup abs((1−x)∂ₓδh), modulo constants in δh, at fixed (t, ξ). The background w is bounded in the same norm, so no further normalization is needed.
- Part (ii) bounds the limsup, relative to A(t), for every perturbation in this norm.
- Part (iii) is a lower bound for all t, for an open set of perturbations. So it controls the liminf also.
- Together they give a top Lyapunov exponent. For a self-similar background it is a mode (4.2). For a general background there is no mode.
- Rates per t and per T agree, because u* − u = 2∫e^{−t′}/ḡ dt′ and ḡ on the cone is bounded.

2.5 **Time translation: ERROR, small.** Sections 2.5 and 3.9 say that it has rate 1 in this frame. A displacement η of the reference ray obeys dη/dt = (1−a)η, so the rate is 1 − ⟨a⟩. Its image ẇ contains η∂_ξ(x e^ξ w). This is unbounded unless w decays like e^{−ξ}.

## 3. Claim 1

3.1 **Step by step.**

| Step | Verdict | Remark |
|---|---|---|
| 3.1 bounds on 𝓔, 𝓔̇, ρ̇ | CORRECT | Only H1 is used. m = O(x²) removes the 1/x. |
| 3.2 | CORRECT | The error is O(ε³b(ξ)), localized near the center. The text states only O(ε³). Step 3.6 needs the localized form. |
| 3.3 | CORRECT | ∫θ̄² = π²/3 − 2π²/6 + 1 = 1. |
| 3.4 | CORRECT | ∫ε⁴e^{−2A}dt ≤ ε²e^{2C₀}/(2c). The bound holds for every start time, so it is uniform as t → ∞. |
| 3.5.1–3.5.3 | CORRECT | No derivative of ẇ is needed. |
| 3.5.4–3.5.5 | CORRECT | Ȧ is O_L(M/ε), so the replacement errors are O_L(ε³M) per unit time and O_L(εM) per window. The end pieces of the ζ integral cost εM∫K(1+ξ). |
| 3.6 | CORRECT | Uses the localized error and ∫abs(w) ≤ C/ε. |
| 3.7 | CORRECT | C₁ contains only F, c, and e^{C₀}. It does not contain L. |
| 3.8 | CORRECT | See 3.2. |

3.2 **Uniformity in time.** The proof iterates windows of length L/ε². L is fixed first, from C₁e^{A} ≤ ½e^{2A}. The constant C_L is then fixed, and ε₀ is chosen last. Each window costs a factor 1 + O(ε²). There are at most C(1+A) windows. So the total error is O(ε²)A in the exponent, for all t. One line is missing: ‖ẇ‖ ≥ c·abs(ℓ(ẇ))ε ≥ c′β. It excludes a cancellation between αw and G.

3.3 **Is the class non-empty? The author leaves this open (8.2). I can close it.**
- Statement. Let f be C¹ on [0, ∞) with 2∫f² = 1 and set N(τ) = ∫_τ^∞f². Assume f(σ)² + f′(σ)² ≤ C N(τ) for all σ ≥ τ, and N(τ₁)/N(τ₂) ≥ c₁e^{c(τ₂−τ₁)} for τ₁ ≤ τ₂. Then for every small ε there is an amplitude s = 1 + O(ε²) such that the data w(0,ξ) = sεf(ε²ξ) give a solution for all t ≥ 0 that satisfies H1–H3.
- Proof. Put Y = 𝓔₀(t) − 1. While abs(Y) ≤ Kε², 3.2 gives e^{2A}·2∫_z^∞w₀² = 1 + O(ε²). With w = e^{A}w₀(ξ₀) + O(ε³b) and the conditions on f, this gives H1 and H3 with constants that do not depend on K, for small ε. Differentiate (2.3) once; the source stays O(ε³b), and this gives H2. A continuity argument closes these bounds.
- Identity 6.1 gives Y′ = 2aY + O(ε⁴). So e^{−2A(t)}Y(t) − e^{−2A(t₀)}Y(t₀) = O(ε²e^{−2A(t₀)}). Fix K much larger than this constant. A solution that reaches abs(Y) = Kε² then keeps the sign of Y until it leaves the weak regime.
- So the amplitudes for which Y leaves upward, and those for which it leaves downward, are two disjoint open sets. s = 1 ± K₁ε² belong to them, one each. An interval is connected, so some s belongs to neither. For this s, abs(Y) ≤ Kε² for all t. ∎
- These solutions are singular at O: r_c → 0 and a does not tend to 0 on the cone. For nonconstant f²/N they are not self-similar. So the class is infinite-dimensional, and the field equations do not forbid it.
- H3 is consistent with the known infinite blueshift at every first singular point (REVIEW_A 5.3.2), but it is stronger. It requires at least linear growth.
- All members have w ~ (1−x)^{cε²}-type decay. So φ has only Hölder regularity slightly above C¹ at the cone. H1 and H3 exclude a background with w ~ e^{−ξ}: then a ≤ Ce^{2A−2t} with A ≤ Cε²t, against H3.

3.4 **H2 is stronger than necessary for the rate.** Let Q(w) = ∫₀¹θ²dx, with bilinear form B. Assume H1, H3, and only abs(∂_ξw) ≤ Fε.
- Then a = Q(w) + O(ε⁴), and (e^{−2A})′ = −2Q(w₀(·+z)) + O(ε⁴e^{−2A}). So 𝓔̃ = 2∫₀^∞Q(w(·+s))ds = 1 + O(ε²).
- The linear flow has one new term: the displacement of the rays gives −e^{A}w₀′(ξ₀)Ȧ. It contributes −∂_zQ·Ȧ to (e^{−2A}Ȧ)′. One integration by parts in t makes this O_L(εM).
- So 3.6–3.8 hold with ℓ̃(ẇ) = 2∫₀^∞B(w(·+s), ẇ(·+s))ds, and the rate is again 2⟨a⟩(1 + O(ε²)).
- Part (i), 𝓔₀ = 1 + O(ε²), does need H2. It is false without it: test 6.2 gives 𝓔₀ between 1.23 and 1.40 at ε² = 0.02, and 𝓔̃ = 0.988.
- Consequence: the energy 𝓔₀ is not the general threshold functional. 𝓔̃ is, in the weak regime. Section 6.2 of INEQUALITY.md names 3.3 as the failing step for smooth backgrounds. The failing assumption is weakness together with H3, not the approximation in 3.3 alone.

3.5 **Excitation by perturbations inside the cone: PROVED for δh, with two limits.**
- The cutoff in 3.8 lies at ξ ~ K/ε², that is δ ~ exp(−K/ε²). The text does not state that δ depends on ε in this way.
- The proof covers perturbations with ℓ₀(ẇ) ≥ C_LεM. A bump of width 1 has ℓ₀ ~ εM. That is the size of the error term. So the theorem does not prove that a given narrow bump excites the growth. It proves it for supports of width at least a large constant in ξ (iterate 3.8 and sum the errors), and for a dense open set. Numerically, narrow bumps near the center do excite it.
- A perturbation with ẇ = 0 near the cone has δh constant there, but δφ = const + const/r. So δφ is not supported inside the cone, and θ on the cone changes at once. Repair: add the condition ∫xẇ dξ = 0. Subtract a bump of amplitude ε/K′ and width K′/ε² far out, where w is small. The sum stays in the open set. So the claim also holds for δφ constant near the cone. The perturbation of the mass on the cone cannot be removed.

3.6 **"Not generated by a symmetry": CORRECT, after the correction 2.5.**
- Field shift: ẇ = 0. Reparametrization of u: no effect, because t uses the area radius of a labeled ray. Scaling: ẇ = ∂ₜw = O(ε³) for all t.
- Time translation and change of the reference ray: ẇ is unbounded for this class, because w cannot decay like e^{−ξ}. So they are outside the space. Their rate 1 − ⟨a⟩ also differs from 2⟨a⟩ for small ε.
- Change of k in the k-family is not a symmetry. It gives ẇ = ∂_kw_k with rate 0. This is consistent with the theorem, because ℓ(∂_kw) = 3k + O(k³), which is inside the error O(εM).

## 4. Claim 2

4.1 **Inputs and 3.11.1–3.11.6: CORRECT.**
- FEEDBACK 3.2.1–3.2.4 were confirmed in REVIEW_K Section 2. Used here: 0 < W < 1 and I < 0. They need only k² < 1/3.
- P′ ≤ −P gives P ≥ ∫P = log(1/x). The constraint formula agrees with `galg` in kss.py. 0 < qPθ < k/2 gives 0 ≤ m ≤ k².
- For x ≤ 1/2: m ≤ C·(mean of θ² on [0,x]) ≤ C′k²/log²(1/x). This is integrable against dx/x.
- k = (1−ρ)w + pθ with all terms ≥ 0 gives 0 ≤ w ≤ 2k. Then abs(θ) ≤ 2kθ̄, the bounds of 3.1 hold, and (1−ρ)w_ξ = −(k²w + 𝓔) gives H2.
- **The layer t ~ exp(−1/k²) is included.** In the variable ξ it is the region ξ ~ 1/k², where w ≈ ke^{−k²ξ}. The bounds hold for all ξ, with constants that do not depend on k. No expansion in t^κ is used. This is why the missing Lemma K_u is not needed.

4.2 **From the invariant cone to an eigenvalue: the text is short; the argument is complete as follows.** The difference D of two vectors w + G₁, w + G₂ satisfies ℓ(D) = 0. It grows by at most C₁e^{A} + C_Lε², while the w-component grows by e^{2A}(1+O(ε²)). So the window map contracts the slopes G/α by a factor close to ½. It has one invariant direction v in the cone {β ≥ ‖G‖}. U(t) commutes with the window map, so U(t)v = c(t)v with c continuous, multiplicative, and positive. Hence c = e^{λt} with real λ. One window gives e^{λL/k²} = e^{2L}(1 + O(k²)). So **λ = 2k² + O(k⁴) is proved**. k₀ and the constant are not explicit.
- Also: for every δ > 0 and k < k₀(δ), there is no other eigenvalue with Re λ > (1+δ)k² and bounded ẇ. Reason: a complement of v grows by at most Ce^{A} per window.

4.3 **Identification with the mode of THEOREM.md: FALSE STATEMENT in 3.11.8, repaired here.**
- The false step. r_in and the gauge solution G_σ have the same leading term t^{e₁}(1, 1/k). G_σ gives ẇ = 0. So the term abs(z)^{−λ/q} cancels. The image of r_in has the exponent (k²−λ)/q, the same as Ψ_in, because γ(G_σ) ∝ c ≠ 0. So a combination of both ingoing solutions has bounded ẇ.
- Repair, step 1. Take the eigenfunction. Near the center its equation gives ẇ_ξ bounded, and the center exponents 0, −1, −2 give analyticity. Use s = −log r_c. Solve qθX = (1−p−λ)X − γ̇ from the center with X = 0 there. This gives a center-regular solution (ρ, w, n) at σ = λ − 1. It satisfies all four equations, because h solves the full system.
- Step 2. λ < q, so σ < −k² and β(G_σ) ≠ 0 (REVIEW_K 4.8). G_σ is center-regular. Add a multiple of it to obtain β = 0. This does not change ẇ.
- Step 3. If γ ≠ 0, then ẇ ~ γ·e₂(e₂−1)·abs(z)^{(k²−λ)/q} up to a nonzero factor. This is unbounded, because λ > k², and e₂ is not 0 or 1. So γ = 0.
- Step 4. ẇ ≠ 0, so the mode is not pure gauge. k² < λ < q puts σ* in (−q, −k²). There THEOREM 2.7 and Lemma L4 apply as written. ∎
- Conversely, an admissible mode has bounded ẇ, so by 4.2 it is the only real or complex one with Re σ > −1 + (1+δ)k².

4.4 **Does it close THEOREM 4.7?** Yes, for the existence of σ* ∈ (−1, −k²) for all sufficiently small k, with the rate, and without SZ Proposition 5.26 or (5.110). THEOREM 2.1–2.3 then hold for all small k. This replaces REVIEW_K, which gives existence for all k² < 1/3 without position or rate. Theorem 2.4 of THEOREM.md still needs assumption D. The conclusion contradicts Singh–Zheng and Zheng, so an expert should read 3.1–3.8 and 4.2–4.3 before any use outside this folder.

## 5. Claim 3

5.1 **Proof: CORRECT**, with these repairs.
- The errors are O(n^j e^{−n′}), with a power of n. θ is only O(1+ξ) when w is bounded. This changes nothing.
- If θ is unbounded at the cone, ȧθ is unbounded and U(t) does not map C⁰ to itself. The lower bound is then trivial. Evaluate η on the bump, not uniformly up to the cone.
- U(t) contains the term ∫ȧθ. So it can be bounded on C^α only if the background θ is in C^α near the cone. For the k-family this means α ≤ κ. The growth condition α < ⟨a⟩/(1−⟨a⟩) = κ is compatible with it. 5.1 of INEQUALITY.md should state this condition.

5.2 **What it implies.** ‖U(t)‖ ≥ c·exp(A − α(t−A)) for each t. The bump depends on t: it starts at ξ = n > t − A(t). If U(t) is bounded on C^α, then for every ω with ‖U(t_j)‖/ω(t_j) → ∞ along a sequence, a residual set of perturbations has limsup ‖U(t)η‖/ω(t) = ∞.

5.3 **What it does not imply.**
- No growth for a given smooth perturbation. A fixed bump reaches the center after a finite time, and the bound then says nothing about it.
- No mode, and no nonlinear conclusion.
- Nothing for α ≥ ⟨a⟩/(1−⟨a⟩). In particular nothing in C¹ of δh when ⟨a⟩ < 1/2.
- No statement about smooth data. The residual set is residual in C^α, and smooth functions are not dense in C^α in its norm.

5.4 The growth statement concerns the same linear blueshift that is known for this family. Li, arXiv:2508.07655, Theorem 1.1, proves nonlinear interior instability below C^{k²/(1−k²)} for the k-family. INEQUALITY.md does not cite it here. New at most: the exponent for general ⟨a⟩, at the linear level.

## 6. Numerical tests

`lag.py` is a new solver. It follows ingoing rays, uses no grid derivative and no interpolation, and shares no code with sim.py. Test 6.1 takes the background data from the author's `t_kfam.bg`, which uses kss.py.

6.1 **k-family** (`t1_kfam.py`, `t1.log`). Values of λ/(2k²):

| k² | bump near center | δφ constant near the cone | kss.py |
|---|---|---|---|
| 0.02 | 1.0177 | 1.0177 | 1.0180 |
| 0.05 | 1.0370 | 1.0369 | 1.0373 |
| 0.1 | 1.0515 | 1.0480 | 1.0519 |
| 0.3 | 1.0123 | 1.0136 | 1.0112 |

- The initial amplitude was corrected by about 6e−5 to keep the discrete background on the threshold.
- Small-k correction from kss.py: (λ/2k² − 1)/k² = 0.847, 0.949, 0.985 at k² = 0.03, 0.01, 0.003. It tends to a finite limit near 1. This supports O(k⁴). At k² = 0.001 kss.py is not reliable (matching residual 4e−4), and I discarded it.

6.2 **Backgrounds that are not self-similar, tuned to the threshold, A up to 3.1** (`t2_general.py`, `t2.log`). The rate is measured from A ≈ 0.35A_end to 0.93A_end, for three perturbations, and divided by 2⟨a⟩.

| background | ε² | sup abs(w_ξ)/ε³ | 𝓔₀(t) | 𝓔̃(0) | rate from δ𝓔₀ | rate from δA |
|---|---|---|---|---|---|---|
| slow (H1–H3) | 0.04 | 1.35 | 1.015 to 1.222 | 0.974 | 1.006 to 1.013 | 0.996 to 1.037 |
| slow | 0.02 | 1.30 | 1.003 to 1.111 | 0.983 | 1.004 to 1.007 | 0.987 to 1.022 |
| long intervals with a ≈ 0 (edge of H3) | 0.04 | 4.5 | 0.984 to 1.482 | 0.963 | 0.934 to 0.951 | 1.001 to 1.065 |
| same | 0.02 | 4.5 | 0.971 to 1.251 | 0.971 | 0.973 to 0.982 | 0.989 to 1.043 |
| fast oscillation of w (H2 violated) | 0.04 | 42 | 1.242 to 1.580 | 0.983 | 0.910 to 0.928 | 0.957 to 1.029 |
| same | 0.02 | 81 | 1.226 to 1.400 | 0.988 | 0.945 to 0.954 | 0.960 to 1.017 |
| slower oscillation (H2 violated) | 0.04 | 9.3 | 1.034 to 1.454 | 0.991 | 1.009 to 1.014 | 0.979 to 1.023 |

- The rate survives in every case. The deviations of the rate from δ𝓔₀ fall by a factor 1.6 to 2.4 when ε² is halved.
- 𝓔₀ does not tend to 1 in the fast case. This confirms that (i) needs H2 and the rate does not (3.4).
- The fast case at ε² = 0.08 did not run: the amplitude search failed. I draw no conclusion from it.

6.3 **Exponents of 3.11.8** (`t3_modeid.py`, `t3.log`). Two center-regular solutions at a generic λ were mapped to ẇ.

| k² | λ | relative residual of proportionality | fitted exponent at log t = −12 | (k²−λ)/q | author's −λ/q |
|---|---|---|---|---|---|
| 0.1 | 0.6 | 1.6e−9 | −0.5549 | −0.5556 | −0.6667 |
| 0.2 | 0.6 | 7.0e−9 | −0.4992 | −0.5000 | −0.7500 |
| 0.1 | 0.3 | 1.1e−9 | −0.1993, still falling | −0.2222 | −0.3333 |

 The two images are proportional up to the shift of log r_c. So the kernel is the gauge direction, and the exponent −λ/q is refuted.

6.4 Outside smallness, k² = 0.57613: ratio 0.923 (author, kss.py). The theorem does not apply there. It shows that the constant 2 is not a lower bound in general. I did not rerun this value.

## 7. Errors by severity

| Severity | Item | Section |
|---|---|---|
| major, repaired | 3.11.8: two separate exclusions claimed; only one linear condition holds, and one exponent is wrong | 4.3 |
| medium, repaired | 3.11.7: existence of the eigenvector and λ real are asserted, not shown | 4.2 |
| medium, wording | "Supported strictly inside the cone" holds for δh, not for δφ, and δ ~ exp(−K/ε²); narrow bumps are not covered | 3.5 |
| medium, omission | Claim 3 does not cite Li's Theorem 1.1 | 5.4 |
| small | Time translation has rate 1 − ⟨a⟩, not 1, and unbounded ẇ | 2.5 |
| small | 3.2 must state the localized error O(ε³b) | 3.1 |
| small | Lower bound of ‖ẇ‖ by β is missing in 3.8 | 3.2 |
| small | 5.1: boundedness on C^α needs the background θ in C^α | 5.1 |
| not an error | H2 is not needed for the rate; the class is non-empty | 3.3, 3.4 |

## 8. Literature

8.1 Singh–Zheng, arXiv:2605.16095 and 2605.16235, state linear and nonlinear stability at the threshold regularity for small k. Claim 2 contradicts their bounds. It does not duplicate them.
8.2 Li, arXiv:2508.07655: the text that I searched (about three quarters) contains no mode, no growth rate, and no functional like 𝓔₀. His instability uses bumps that move to the cone.
8.3 An–Tan and Liu–Li: the search results showed no overlap. I did not read these papers.
8.4 The rate 2k² for the k-family is in SMALL_K.md as a formal result. Claim 1 for general weak singular points, and the functional 𝓔₀ or 𝓔̃, were not found. The search was two web queries and one paper. It does not establish novelty. Christodoulou's papers of 1991 to 1993 should be checked for 𝓔₀.

## 9. Not checked

- 9.1 Theorem 2 of 3.10: I read it and found no error, but I did not test it. The statements on trapped spheres are formal, as the author says.
- 9.2 Section 7 (budget), the threshold solution data in 4.5, 5.4, and 6.3, and the script `t_chop.py`.
- 9.3 Lemma L4, Lemma U, and THEOREM Section 6 were used as given.
- 9.4 Explicit constants, ε₀, and k₀.
- 9.5 3.3, 3.4, and 4.3 of this report need a second reader. In 3.3 the differentiated equation and the continuity argument are written briefly.
- 9.6 Whether O is visible from outside for the backgrounds of 3.3.
- 9.7 All numerics are double precision and not certified. One grid resolution was used in 6.1 and 6.2.

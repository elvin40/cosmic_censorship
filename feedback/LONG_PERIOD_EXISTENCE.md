# Construction of the long-period echoing solutions: how far it can be carried (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. In the spherically symmetric Einstein-scalar model, a conditional theorem gives a growing mode for all long-period zero-drift echoing solutions. Its first hypothesis without any argument is the existence of those solutions for period tending to infinity, with convergence to a scaling limit at a stated rate. This run attacks that hypothesis.

**Result. Existence for all long periods is not proved, and the direct route (matched asymptotics plus Newton–Kantorovich) fails in the present formulation.**
1. **A local law dk/ds = F(k) does not exist.** The expected solvability condition is empty. The linearized core operator has a kernel (constant, scaling) and no cokernel on decaying functions, so every slow motion of the core is admissible at every algebraic order (Proposition 1; the algebra and the induction are PROVED HERE, one sign hypothesis is NUMERICAL). The data agree: at equal drift, dg/ds falls like 1/H.
2. **The first correction of the core is derived and confirmed without a fitted number.** For solutions 5 and 6 and 0.25 ≤ g ≤ 0.45 it lowers the error against the frozen core by a factor 5 to 13, from about 0.35/H to 0.3/H² to 0.65/H² [NUMERICAL].
3. **The limit curve is fixed by a global matching problem, which I did not solve.** Its algebraic part is explicit: the waves that are stationary on the core lie on the circle |p−3/2| = √3, and one half period is the map p → (2+√3)p (Section 3). Two trial closures failed. The number c ≈ 2.08 stays **measured, not derived**.
4. **The hyperbola U|V| = const is not the curve** in the computed range: the measured H|dg/ds| at g = 0.35 is 0.51, the hyperbola needs 0.69.
5. **Period condition.** The phase of the wave between past cone and core, divided by 2π, equals n+0.051, 0.060, 0.071, 0.074, 0.079 for solutions n = 2 to 6. So consecutive solutions differ by one full turn. With c and the offset read from solution 5 alone, the periods of solutions 3, 4, 6 come out as 11.322, 15.005, 22.371 (computed: 11.325, 15.012, 22.392).
6. **The inverse of the linearized periodic operator grows exponentially:** 5·10³, 2.5·10⁵, 2.7·10⁶, 4.8·10⁷, 1.8·10⁹ for solutions 2 to 6, about e^{1.7H}. Weights do not repair it: the best diagonal weight on the tested blocks gains a factor 3 to 10 and keeps the exponential growth. Many directions are nearly singular: 0, 3, 6, 12, 17 singular values above 10³ on 84 test residuals.
7. An algebraic expansion in 1/H has a residual that is far too large for such an inverse. The selection of the curve and of the period happens in terms that are exponentially small.

**Implication:** the first hypothesis of the conditional theorem stays open. The reason is now precise: to all algebraic orders there is a whole function of freedom (the core curve), and the conditions that fix it are exponentially small. A proof must use the core curve as an unknown and needs a leading-order equation for it. That equation is not available.
**Verdict: bad** for the proof of existence by matched asymptotics alone; **good** for the structure (one wrong step removed, one expansion confirmed); **neutral** for WCC and SCC.

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened), **NUMERICAL** (no enclosure), **HEURISTIC** (formal), **OPEN**, **REFUTED**. Scripts and logs: `long_period_existence/`. [PA] PLATEAU_ASYMPTOTICS, [FS] FAMILY_STRUCTURE, [S6] SOLUTION_6, [CL] CONE_LONG_PERIOD, [L] LADDER, [MC] MODECOUNT, [CLD] the public repository nmoinvaz/choptuik-large-d (unrefereed).

**Notation.** ρ_c = core radius, X = x/ρ_c, y = log X, s = clock of the plateau, g = d log ρ_c/ds, k = (1+g)/(1−g), W = B/(λx), σ = Xh_X, H = P/2, L = 2+√3, ℓ = log L = 1.31696. On the plateau φ = T, r = e^ρ, U = T−ρ, V = T+ρ; the past cone is V = 0 and the core curve is V = γ(U) < 0, with dV/dU = g and dU = 2ds.

---

## 1. The slow dynamics

### 1.1 The expansion
Put h = s+log x+C₀+D(X;g(s))+h₁+h₂+…, where D = F−y is the frozen core of [PA] (1.4), normalized to 0 at infinity. The constant C₀ is fixed, because the plateau is an exact solution. At first order
> (1.1) g′ ∂_gD = (W−1+g)σ₁+W₁(σ+aθ)+W(a₁θ+aθ₁), θ₁′ = σ₁−θ₁, l₁′ = 2θθ₁−a₁, a₁ = (1+a)l₁, W₁ = Ww₁, w₁′ = a₁.

The prime on θ₁, l₁, w₁ is d/dy. The center is regular. The condition w₁ = 0 at the center is the definition of ρ_c.

> **Proposition 1 [PROVED HERE, given (N)].** *Assume (N): W−1+g > 0 for all X on the frozen core with parameter g, for g in an interval I ⊂ (0,1). Let ĝ be a smooth function with values in I, and g(s) = ĝ(εs). Then the expansion has a unique solution at every order in ε, with a regular center. Every term tends to 0 as X → ∞. For g > 7−4√3 it decays like X^{−(1+g)/(2g)} times a power of log X. No condition on ĝ appears at any order.*
>
> *Proof.* By (N), (1.1) can be solved for σ₁. It becomes a linear system of three ordinary differential equations in y. At y → −∞ the regular solutions form a line, and the free number is w₁ at the center. That line is the scaling direction σ. So w₁ = 0 selects one solution. At y → +∞ the coefficients converge exponentially to constants, and the characteristic polynomial of the system is
> (1.2) (z+2)(gz²+(1+g)z+4)/g.
> All roots have negative real part. So every solution decays when the right side decays. ∂_gD decays by the same polynomial. At order j the right side contains ∂_s of the previous term at fixed X and products of earlier terms; all of them decay with at most powers of y in addition. Induction. ∎

(1.2) was checked symbolically (`algebra.py`). **(N) is NUMERICAL:** the minimum of W−1+g is 0.81g to 0.97g for g = 0.08 to 0.8 (`core1.log`). The regular family itself and its convergence to the plateau are also numerical inputs.

- **Consequence for the task.** The plan was: project on the adjoint null vector and obtain dk/ds = F(k). On decaying functions there is no adjoint null vector for the steady problem. The kernel (constant, scaling) is not matched by a cokernel. The step is **REFUTED**.
- *Reason in the equation.* A core with k > 1 has no past cone of its own. Waves enter it from outside, and they steer it. In the same sense the central field is a free function for weak interiors (UNIFORM 2.3, PROVED there).
- *The expansion is not uniform.* The powers of log X come from the change of the decay exponent with g. So it holds for log X ≪ √H. Beyond that the form e^{HS} of Section 3 is needed.

### 1.2 Test of the first correction
`core1.py`. g and g′ are read from the stored solution, by a local cubic fit in a window of 0.3. The response (1.1) is computed from the ODE. **Nothing is fitted to the fields.** Entry: largest error of (θ,a) on X < 4, frozen core → with (1.1).

| g | solution 4 | 5 | 6A | 7 (approx.) |
|---|---|---|---|---|
| 0.45 | 0.042 → 0.010 | 0.044 → 0.006 | 0.038 → 0.005 | 0.026 → 0.010 |
| 0.40 | 0.048 → 0.007 | 0.042 → 0.007 | 0.033 → 0.004 | 0.030 → 0.005 |
| 0.35 | 0.048 → 0.007 | 0.035 → 0.005 | 0.031 → 0.003 | 0.031 → 0.003 |
| 0.30 | 0.040 → 0.009 | 0.032 → 0.003 | 0.027 → 0.003 | 0.025 → 0.003 |
| 0.25 | 0.030 → 0.029 | 0.028 → 0.005 | 0.025 → 0.003 | 0.021 → 0.002 |
| 0.20 | – | 0.065 → 0.066 | 0.020 → 0.010 | 0.018 → 0.002 |

- At g = 0.35 the remaining error times H² is 0.38, 0.39, 0.32 for solutions 4, 5, 6. This supports an error of order H^{−2}.
- Solutions 6A and 6B agree. At the lower right end the front enters X < 4 and the expansion fails (solution 4 at 0.25, solution 5 at 0.20). At g ≥ 0.5, near the arrival of the front, it gains less and sometimes nothing.
- So the error 0.35/H reported in [PA] 1.1 is the term g′h₁.

### 1.3 The measured slow motion
Values of H·|dg/ds| (`law.log`):

| g | 4 | 5 | 6A | 7 (approx.) | hyperbola, 4√3g^{3/2}/c with c = 2.08 |
|---|---|---|---|---|---|
| 0.20 | – | 0.379 | 0.377 | 0.359 | 0.298 |
| 0.25 | 0.423 | 0.421 | 0.422 | 0.426 | 0.416 |
| 0.30 | 0.486 | 0.447 | 0.481 | 0.539 | 0.547 |
| 0.35 | 0.523 | 0.506 | 0.509 | 0.595 | 0.690 |
| 0.40 | 0.441 | 0.582 | 0.526 | 0.454 | 0.843 |

- *No local law.* A law dg/ds = F(g) would give equal dg/ds at equal g. At g = 0.25 dg/ds is −0.0564, −0.0451, −0.0377, −0.0327. Times H it is constant to 1 %.
- *Scaling.* The product is a function of g alone within 1 % at 0.25; the spread of the converged solutions is 8 % at 0.30 and 3 % at 0.35. At g ≥ 0.4 it scatters by 15 % or more, and no limit is visible.
- *The hyperbola is refuted in the computed range.* Z/H is constant to 4 % ([FS] 3.1), but the slope shows a large difference, and it does not decrease from solution 4 to 6.
- **The predicted core curve asked for in the task cannot be given:** the modulation equation leaves it free.

---

## 2. The period condition

**Derivation [HEURISTIC].** The deviation from the plateau obeys Y_UV = ¾Y and passes from one half period to the next by the boost (U,V) → (LU,V/L) ([MC] Section 3, formal). The background repeats with φ → −φ, so the mass deviation has rate 0. This is boost weight −s₀, s₀ = H/ℓ. Its phase between past cone and core, for a core at 3U|V| = Z², is
> (2.1) Φ = √(Z²−s₀²)+s₀ arccos(−s₀/Z) = πH·G(c), c = Z/H.

On the core the deviation has a fixed phase, because the core is regular. On the past cone the wave is real. At the re-entry of the front, a phase advance of π reverses the sign of the deviation, and the front then leaves the strip |θ| < 1 on the wrong side ([MC] 6.5, formal). So the phase advances by 2π per solution: **Φ = 2πn+const+o(1), and the step of P is 4/G(c).** For a general limit curve it is 4π/Θ, Θ = phase per unit of H. (2.1) was known in [MC] and [FS]. New here is the test with the corrected periods and the constant offset.

**Test** (`period.log`) [NUMERICAL]. c is the time mean of Z/H on the stored solution (measured).

| n | P | c | Φ/(2π)−n | 4/G(c) | P of the next one from this row | computed P of the next one |
|---|---|---|---|---|---|---|
| 2 | 7.69631 | 2.0113 | 0.0512 | 3.7521 | 11.448 | 11.325 |
| 3 | 11.32497 | 2.0610 | 0.0598 | 3.7012 | 15.026 | 15.0115 |
| 4 | 15.01152 | 2.0742 | 0.0706 | 3.6878 | 18.699 | 18.6882 |
| 5 | 18.68817 | 2.0790 | 0.0743 | 3.6829 | 22.371 | 22.392 |
| 6 | 22.39178 | 2.0783 | 0.0786 | 3.6837 | **26.076** | not converged; 26.08 to 26.13 |
| 7 | 26.08 (input) | 2.0744 | 0.0724 | 3.6876 | – | – |

- *With two numbers from solution 5* (c and the offset 0.0743): P_n = 3.6829(n+0.0743) gives 7.639, 11.322, 15.005, 22.371, 26.054 for n = 2, 3, 4, 6, 7. These are forecasts with measured constants and not a derivation.
- The offset drifts slowly. An offset change of 0.004 changes P by 0.016. This is the size of the non-monotone steps (3.687, 3.677, 3.704). So the formula does not explain them, and it does not exclude a limit step between 3.67 and 3.70.
- A direct count of the zeros of 1−a and θ−1 between core and past cone gives 2 or 4 for all solutions. The tail of the front covers the smaller wave beyond log X ≈ 3 to 4. **So the integer n is not visible as a count in the background** (`period.log`).

---

## 3. The equation of the limit curve: what is known

### 3.1 Algebra
> **Proposition 2 [PROVED HERE, algebra].** *Consider waves e^{pU+3V/(4p)} on the plateau. The mass deviation is Y/r, r = e^{(V−U)/2}. It is stationary along a curve of slope dV/dU = g if and only if p²+(1−g)p/2+3g/4 = 0. For 7−4√3 < g < 7+4√3 the roots are complex, g = 4|p|²/3, and they lie on the circle |p−3/2| = √3.*
> *Proof.* Stationary means p+3g/(4p) = (g−1)/2. The roots are conjugate, so their product gives |p|² = 3g/4 and their sum gives Re p = −(1−g)/4. Eliminate g. ∎

- The circle meets the real axis at p = 3/2−√3 (g = 7−4√3 = 0.0718, k = 2/√3) and p = 3/2+√3. The static core (g = 1, k = ∞) is at p = i√3/2. The moduli √3/2 and √3−3/2 have the ratio L. So the boost maps k = 2/√3 to k = ∞.
- The measured drift runs from about 4.8 to 1.4, inside this range.

### 3.2 The matching problem [HEURISTIC]
Write Y = ∫e^{pU+3V/(4p)−m(p)}dp. To leading order in H:
> (3.1) m(p) = (p+½)U+(3/(4p)−½)V−iΘ on the arc of the circle with g = γ′(U), U, V real, V = γ(U) (the core);
> (3.2) m(Lp) = m(p)−H (boost); (3.3) m is real for p > 0 (real field, smooth at V = 0).

- (3.1) alone does not restrict γ. Every real-analytic γ gives an analytic m near the arc. This repeats Proposition 1 in the far region.
- (3.2) and (3.3) connect the two ends of the arc and would fix γ and Θ. But the arc covers only a part of one period of log p (g from 0.65 to 0.15 is a factor 4.3; a full period is L² = 13.9). On the gap the condition comes from the passage of the front through the core. That is a nonlinear problem of order one with no small parameter. **No equation for the gap is known.**

*Trial 1:* let the arc cover the full period, g from 1 to 7−4√3. *Trial 2:* arc 0.65 to 0.15, no condition on the gap. Least squares with up to 8 Fourier modes (`circle.py`). In both the system is ill-conditioned (ratio of singular values 10⁻⁶ to 10⁻⁸), and the solutions are not admissible: V changes sign or U grows without bound with the number of modes. **Both closures fail.** This does not show that the matching problem has no solution.

**First missing step: a closed condition on the gap.** Without it c, the curve, and Θ (about 3.41 from the data) are not derived.

---

## 4. A rigorous proof: what it needs, and where it fails

### 4.1 The implication
Let 𝓕(h,H) = 0 be the periodic problem h_t = f(h), h(t+H) = −h(t), with one phase condition.

*Neutral directions.* They were checked one by one. The constant changes sign under h(t+H) = −h(t), so it is excluded. The shift of the label has the multiplier e^{(1−κ)H} → L = 3.73 in modulus, which is not 1. The choice of the singular time does not occur at a fixed label of C. The time translation h_t has multiplier 1. It is the only neutral direction, and the unknown H with the phase condition removes it. Growing modes are no obstacle. That no further multiplier equals 1 is NUMERICAL for solutions 2 to 6 (the bordered system is invertible).

> **Theorem 3 [PROVED HERE as an implication; standard Newton–Kantorovich].** *Let X_n, Y_n be Banach spaces. Assume for a sequence H_n → ∞:*
> *(E1) a limit curve γ and numbers H_n that solve the matching problem of Section 3;*
> *(E2) approximate solutions Z̃_n ∈ X_n built from γ with ‖𝓕(Z̃_n)‖_{Y_n} ≤ ρ_n;*
> *(E3) D𝓕(Z̃_n): X_n → Y_n is invertible with ‖D𝓕(Z̃_n)^{−1}‖ ≤ M_n;*
> *(E4) D𝓕 is Lipschitz from X_n to the operators X_n → Y_n with constant K_n on the ball of radius 2M_nρ_n;*
> *(E5) 2K_nM_n²ρ_n ≤ 1;*
> *(E6) the norm of X_n controls C^j up to the past cone with j > κ/(1−κ), and the field on the core in the scaled variables.*
> *Then for each n there is an echoing solution within 2M_nρ_n of Z̃_n. It is smooth at the past cone. If M_nρ_n → 0 at a rate, it converges to the scaling limit at that rate.*
> *Proof.* Newton–Kantorovich with η = M_nρ_n: K_nM_nη ≤ ½ gives a zero at distance at most 2η. Smoothness: the periodic solution in C^j, j above the threshold, is smooth, by the gain of one derivative per step that is used for L5 (EXIT_ECHO Lemma 2.1 applied to the equation for the derivatives). ∎

| hypothesis | status |
|---|---|
| **(E1)** | **OPEN. This is the first hypothesis that has no argument** |
| (E2) | core: formal at every algebraic order (Proposition 1). Plateau and front: exact solutions. Passage of the front through the core: no approximate solution except the numerical ones |
| (E3) | invertible for solutions 2 to 6; M_n grows exponentially (NUMERICAL) |
| (E4) | the equation is quasilinear (term Bh_x), so 𝓕 loses one derivative. In C^j norms (E4) is false as it stands. Norms of analytic functions, as in the cited work, avoid this |
| (E5) | **fails for algebraic expansions** if M_n grows exponentially |

### 4.2 The inverse, computed
`inv.py`, `svdinv.py`, `invana.py`. The solver of [S6] is imported without change. For solutions 3 and 4 the meshes near the past cone were first refined (`remake.sh`; P = 15.011519051 is reproduced). Test residuals: 7 radial bands × 6 time windows × 2 shapes. "Norm" is the sum over blocks of the largest responses in sup norm. So it is an estimate for these test functions and **neither an upper bound nor the exact norm**.

| solution | 2 | 3 | 4 | 5 | 6A |
|---|---|---|---|---|---|
| H | 3.848 | 5.662 | 7.506 | 9.344 | 11.196 |
| norm M | 5.2e3 | 2.5e5 | 2.7e6 | 4.8e7 | 1.8e9 |
| growth exponent per unit H | – | 2.1 | 1.3 | 1.6 | 1.9 |
| residual in the core: response | 0.7 | 1.0 | 1.5 | 2.1 | 3.8 |
| residual at the past cone: response | 3.4e3 | 1.4e5 | 1.9e6 | 2.5e7 | 4.4e8 |
| change of H per unit residual, largest band | 4.6e2 | 1.3e4 | 4.6e5 | 1.1e7 | 8.8e7 |
| best diagonal weight in place and time | 1.1e3 | 4.0e4 | 5.1e5 | 1.6e7 | 1.8e8 |
| singular values above 10; 100; 1000 (of 84) | 5; 2; 0 | 10; 6; 3 | 17; 11; 6 | 22; 17; 12 | 26; 22; 17 |

- **The sensitivity grows like e^{1.7H}** (mean over the range). The ratio between past cone and core is 10⁸ for solution 6. This quantifies the factor 10⁷ of [S6], which was measured with rough residuals.
- **A weight does not repair it.** The best diagonal weight gives the spectral radius of the block matrix. It also grows exponentially. The reason: a residual near the past cone moves the core curve and the period, and this changes the field everywhere, also near the cone. I expected the opposite before the computation.
- **The nearly singular directions are many, and their number grows.** They agree with Section 1: a deformation of the core curve is a large change of the solution that costs very little residual. I did not verify the identification direction by direction. For solutions 5 and 6 the leading one carries the change of the period (cosine 0.99).
- *Size of the needed residual.* With K_n of order 1, (E5) needs ρ ≤ 2·10⁻¹⁶ for solution 5 and 2·10⁻¹⁹ for solution 6. The first-order core has an error of 3·10⁻³. For large H an expansion with a fixed number of terms has the residual H^{−j}. This cannot balance e^{−3.4H}.
- *Side remark on solution 6.* Its residual near the cone is 10⁻⁷ to 10⁻⁸, and the worst amplification is 10⁸ to 10⁹. So the residual alone does not bound the error of P. The evidence remains the agreement of two grids (8·10⁻⁴).

### 4.3 Which formulation could repair it
1. *Weights near the past cone:* no (4.2).
2. *Analytic norms:* they are needed for (E4) and for smoothness at C. They do not remove the nearly singular directions, because the deformations of the curve are themselves analytic.
3. *The core curve as an unknown* (Lyapunov–Schmidt reduction). Split the unknown into the curve γ and a remainder. For a given γ solve for the remainder by integration from the center outward (the method of `march.py` in [S6]). The remaining equation is the smoothness at the past cone. Its size is exponentially small, so it must be divided by its leading exponential, which is the function m of Section 3. The reduced equation would be (3.1) to (3.3) plus the gap condition, with corrections O(1/H). **This is the only formulation in this list without an identified obstruction in principle.** It needs (E1), a nondegenerate solution of it, and exponentially accurate estimates of the far wave. None of the three exists.
4. *Computer-assisted proof for single solutions* (2 or 3, M = 10⁴ to 10⁶): the obstacles above do not apply, since the residual can be made 10⁻³⁰. This gives no statement for H → ∞.

---

## 5. Smoothness at the past cone, and the exterior

**κ as a function of H.** Under the hypotheses of [L] Theorem B, P(1−κ) → 2ℓ. In the construction 1−a is the sum of one exact transition per half period and exponentially small terms, so
> (5.1) κ = 1−ℓ/H+O(e^{−2H/√3}/H) [first two terms PROVED under (H1) to (H3) of [L]; the size of the remainder HEURISTIC].

| solution | 2 | 3 | 4 | 5 | 6A |
|---|---|---|---|---|---|
| κ−(1−ℓ/H) | 3.2e−3 | 2.6e−4 | −3.5e−5 | −3.7e−6 | 6.0e−7 |
| (P(1−κ)−2ℓ)·e^{2H/√3} | −2.1 | −2.0 | 3.0 | 3.3 | −5.6 |
| threshold κ/(1−κ) | 1.95 | 3.30 | 4.70 | 6.10 | 7.50 |

- No constant is fitted. The product in the second row is bounded and changes sign. For solution 6 the difference 1.3·10⁻⁵ depends on the last digits of κ.
- **Regularity.** The general solution near C contains (1−x)^{κ/(1−κ)}, and κ/(1−κ) = H/ℓ−1+o(1) = 0.759H−1. A solution in C^j up to C with j above this number is smooth. So smoothness is a condition on a number of derivatives that grows linearly in H. A construction in one fixed C^j would give, for large H, only solutions of finite regularity. This is a second reason for analytic norms.
- The approximate solution (exact transition, plateau, core) is analytic across C. The stored solution 6 is smooth at C to 10⁻¹⁰ ([S6]), but that test is weak for large H, since the nonsmooth term is small near C also for wrong fields.

**Exterior.**
- Near C the exterior is the exact transition continued to V > 0. There 2m/r ≤ ½ ([L] 9.3), so there is no trapped sphere at bounded V [HEURISTIC, by continuity from the limit].
- Farther out the deviation grows like e^{√(3UV)}. So at UV of order H² it can reach order one, and the solution leaves the plateau. What follows there is OPEN. Solutions 1 to 3 have untrapped exteriors (SECOND 7, THIRD 1.3, NUMERICAL). For solutions 4 to 7 the exterior was not computed, here or in the files that I read.

---

## 6. Conclusion

| question | answer |
|---|---|
| strongest statement proved | Proposition 1: to all algebraic orders each slow core motion is admissible (given (N) and the frozen family). Proposition 2: the circle |
| conditional statement | Theorem 3, hypotheses (E1) to (E6) |
| first hypothesis without an argument | (E1): existence of a solution of the matching problem for the limit curve. One of its conditions, the one from the passage of the front through the core, is not even written in closed form |
| period step | 4π/Θ with Θ from the limit curve; 3.68 with the measured curve; not derived |
| **does existence for all long periods look provable by this route?** | **No, not now.** The unknown curve is fixed only by exponentially small terms, the inverse grows like e^{1.7H}, and the leading-order equation is missing. With a nondegenerate solution of that equation a proof by reduction to the curve would be conceivable |

**Consequence for [PA] Theorem 2.** The rate 1/H for the background is now explained by (1.1). It is a statement about the core *given* g(s). Convergence of g(s) itself has no argument.

**Next steps.** (1) Passage problem: compute the response of a frozen core with parameter g_e to the exact front, and find for which incoming waves it settles on a frozen core g_s. This would give the gap condition. (2) Solve (3.1) to (3.3) with that condition; the test is Θ = 3.41 and H|dg/ds| = 0.42 at g = 0.25. (3) Exterior of solution 4.

---

## 7. Constants: derived, measured, or chosen
- *Derived:* ∂_gD, h₁, (1.2), the circle, the threshold g = 7−4√3, ℓ, G(c), (5.1), H/ℓ−1.
- *Measured on the solutions:* g(s), g′(s), c = 2.01 to 2.08, the offset 0.05 to 0.08, the growth exponent 1.7 of the inverse, Θ ≈ 3.41.
- *Chosen:* windows of the fit (0.15 on each side), X < 4, 7 bands, 6 windows, 2 shapes, 84 test residuals. The effective core radius in c uses the constant 0.12 of [MC].

## 8. Weak points and search record

**Weak points, most serious first.**
1. Section 3.2 is formal. The leading-exponential form of Y ignores factors of order one at the fronts and possible zeros of the transform. If these zeros have a density of order H, (3.1) to (3.3) change.
2. The norm of the inverse is estimated on 84 smooth residuals. The true norm is larger or equal up to the sum over blocks. Its exponent varies between 1.3 and 2.1 per unit H on five solutions. An exponential law is a fit to five points.
3. The unweighted and weighted norms tested are of sup type with diagonal weights. Other norms, for example with derivatives along the curve, were not tested.
4. In Proposition 1 the induction on decay with powers of y is written briefly. (N) and the frozen family are numerical. Solvability of the formal series is not the existence of an exact solution with the given curve.
5. The comparison in 1.2 uses g′ from a numerical derivative. Its noise explains part of the scatter at g ≥ 0.4.
6. The integer step of Section 2 rests on the formal argument of [MC]. The agreement uses n as a label, c from the background, and the constant Z approximation, although Section 1.3 shows that the curve is no hyperbola.
7. The smoothness step in Theorem 3 quotes a linear lemma for the equation of the derivatives. I did not write out the nonlinear version.
8. Process rules. One run for solution 6 used 3.26 GB (limit 3 GB). I stopped it by its process id and repeated it with fewer threads (2.1 GB). Temporary files outside the repository (1.9 GB) left less than 1 GB of free disk space for about six minutes; they are deleted.

**Search record.**

| source | opened | content and comparison |
|---|---|---|
| Reiterer, Trubowitz, arXiv:1203.3766 | PDF text, read in part (introduction, Section 1.1, statement of the norms in Section 4) | "Starting from an explicit approximate solution, we show that nearby there is a true solution." Contraction mapping, computer-assisted, Fourier–Chebyshev series with weighted ℓ¹ norms (weights κ₁^{\|m\|}κ₂^{\|n\|}, that is, analytic functions). One solution with half period 1.72. "We do not study perturbations." I found no statement on further solutions by a word search. This is the scheme of Theorem 3 with a numerical approximate solution. It does not address H → ∞ |
| [CLD], notes LADDER_LAW (first part), REVERSAL_CORE (Sections 1, 2, 5), STEP_FIXED_D (by an extraction tool) | yes, state of 2027-01-01 | **Closest prior work.** REVERSAL_CORE, for D = 4: "The self-similar equations alone select no rate", the miss from the self-similar solution falls "about as 1/h", "What is missing is a law for F within a rest." Results 1 and 2 here agree and add the reason (no cokernel) and the explicit first correction. LADDER_LAW, for D = ∞: "a solution is smooth only when two exponentially small disturbances cancel", the phase grows by 2π per solution, "No law is proved". So selection by exponentially small terms was stated there first, for D = ∞. There the curve is known up to one number (curvature flow); at D = 4 no such equation is known |
| Glogić, Hilditch, Wallauch, arXiv:2512.16623 | abstract | existence of a countable family of discretely self-similar solutions, for a wave maps type equation into the circle. Whether an explicit formula is used I did not check. The Einstein equations are not treated |
| Zenodo 25566023, 25582424; repository marcoshernanz/critical-collapse (README) | titles; README in part | computer-assisted proofs for the first solution (D = 4, D = 5), unrefereed. No statement on long periods in the parts read |
| Cicortas, Kehle, arXiv:2412.09540 | title and search summary | exteriors, not interiors |
| Ecker, Ecker, Grumiller, arXiv:2611.07007 | abstract | large D, critical solution only |
| multi-bubble constructions for wave equations (arXiv:1907.06885, 2501.08396, 2603.01793) | search summaries only | modulation theory with known laws for the parameters. Here the law is missing |

- *Channels:* four web queries, four arXiv API queries ("discretely self-similar" with "long period" returned nothing), Zenodo, GitHub, INSPIRE (one query each).
- *Not opened:* Halldórsson's paper on curvature flow in the Minkowski plane; works on exponentially small selection (Kruskal–Segur and successors), which are the natural technical model for 4.3 item 3.
- **No novelty is claimed.** In this small search I did not find the first-order core correction, the circle |p−3/2| = √3, or the growth of the inverse with the period.

## 9. Files (`long_period_existence/`; run there with `../.venv/bin/python`)
`core1.py` (Section 1), `law.py` (1.3), `survey.py` (copy from `family_structure/`), `period.py` (Section 2), `circle.py` (3.2), `algebra.py` (symbolic checks), `newton6.py` (copy from `solution_6/`, states in this folder), `remake.sh` (refined solutions 3 and 4, then the inverse), `inv.py`, `svdinv.py`, `invana.py` (4.2). `st/`: s3D, s4D (converged on the refined meshes). `res/`: block matrices. `out/`: data of solutions 5 to 7. `logs/`: all numbers of the tables. `remake.sh` links two start states from `cone_long_period/st/`; the links were removed.

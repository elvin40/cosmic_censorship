# The linearized flow as a difference of two positive operators, and the size of the 2m/r term (2027-01-01)

> **Withdrawn (2027-01-01).** Proposition 1 and result 1 (kernel negative on the exact plateau) are withdrawn: constant theta forces sigma = theta, and the kernel on an exact plateau is 3 > 0 (`QUADRATIC_CONES.md`, confirmed in `REVIEW_QUADRATIC_CONES.md`, Section 5). Proposition 4 and the budgets are not affected.

**Link to WCC/SCC.** Both conjectures need a stability statement; in the spherically symmetric Einstein-scalar model two reviewed criteria reduce it, for a given limit set, to (H1): a strictly invariant cone field for the linearized flow, with uniform margin. (H1) is open whenever a zero of θ passes through the past cone. This run tests a route in which the hypothesis "not enclosed by trapped surfaces" (2m/r < 1) bounds the term that breaks positivity.

**Result: the route fails.** (H1) is not proved for any background with a passage.
1. *The splitting is exact* and reproduces the linearized flow to 2·10⁻⁶ or better (Section 1). But **the 2m/r term is not the main negative term.** After its removal 85 to 93 % of the integrated negative part remains on the solutions with a passage. The kernel is negative even on the exact plateau, where θ² = 1 > 2m/r = ½ and θ has no zero (Proposition 1, PROVED HERE).
2. *A quantitative form of the desired theorem holds* (Theorems 2 and 3, PROVED HERE). A cone of projective diameter Δ around a positive reference solution stays positive if the budget b satisfies **b < ½ log coth(Δ/4)**. A small diameter helps only through a logarithm: the bound is 1.6 to 2.1 for Δ = 0.149 to 0.059.
3. *The budget is too large.* On the passage b = 19, 31, 38, 45, 51 for solutions 1 to 5, 58 and 65 for the approximate solutions 6 and 7, and 39 to 60 for the drift solutions. It grows by about 7 per solution. The 2m/r term alone gives 3.2, 6.9, 8.7, 10.5, 12.3.
4. *The hypothesis "a positive reference solution exists" also fails, and no other splitting repairs this* (Proposition 4, PROVED HERE; its spectral input is NUMERICAL). The leading half-period multiplier of solutions 1 to 5 is negative. A solution that stays positive in a frame with the period H forces a positive one. For solutions 1 to 5 there is a second reason: the flow grows faster than P alone (2.674 against 2.394 for solution 1). So there the negative part Q does not reduce the growth, it increases it. This excess falls with the period and is not present in the approximate solutions 6 and 7; the first reason remains.
5. *"Not enclosed" does no work here.* Inside the past cone 2m/r ≤ 0.553 on every stored solution, and 0.25 on K = 1/3. The control K = 1/3 has b = 0 and passes the criterion.

**Implication:** a bound of 2m/r cannot give the cone in the variable p = ∂_xδh, neither pointwise nor integrated. The order p ≥ 0 itself must be given up during the passage: for zero drift, any cone field that works must turn from an order into its negative over a half period.
**Verdict: bad for this route (excluded for a structural reason, not only by constants); neutral for WCC and SCC; good for the exact statement of what a perturbation argument can and cannot give.**

One author (AI), no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `positive_split/`.
[CE] CONE_FROM_EQUATION, [CT] CONE_THEOREM, [CC] CENTER_TOOLS, [FP] FRONT_PASSAGE, [RD] REVIEW_DOMINATION.

---

## 1. The splitting

Notation of [CE]: label of the center, p = ∂_xδh, μ = 2m/r = a/(1+a), D = ∂_t−(B−x)∂_x, V = (B/x)(σ+aθ). For w < x put
> m̂ = B(x)⁻¹∫_w^x2θB ds/s, M̂ = x∫_w^x(1+a)(yB)⁻¹[∫_w^y2θB ds/s]dy/y, c₂ = (1+a)(2σ−3θ+θ³), Q_V = (x²/B)V_x.

The kernel of [CE] (1.1) is k = (w/x)k̃ with
> (1.1) **k̃ = 3(1+a)θ² + c₂m̂ + Q_VM̂ − 3(1+a)μ.**

So the diagonal value −3a at a zero of θ is −3(1+a)μ = −3μ/(1−μ). It is bounded if μ ≤ μ₀ < 1. The other two terms vanish on the diagonal and have no sign.
Write p_t = (P−Q)p, with s⁺ = max(s,0), s⁻ = max(−s,0):
> (1.2) Pp = (B−x)p_x+(2aB/x−1)p+(B/x³)∫₀^xw k̃⁺p dw, Qp = (B/x³)∫₀^xw k̃⁻p dw.

P generates a positive evolution family on C[0,1] (rays and a Picard series with nonnegative terms), and Q(t) ≥ 0 is bounded, since k = O(xw). This is the smallest possible Q for the order p ≥ 0. The "2m/r term" is Q_μp = (3aB/x³)∫₀^xwp dw, and Q_μ1 = 3aB/(2x).

**Check [NUMERICAL]** (`check.py`). I compare the kernel form P−Q with the full Jacobian of the field equation. *Pointwise*, relative to the memory term at 10 phases: at most 8·10⁻⁵ (solution 3, median 9·10⁻⁶). *As a flow* over a half period of solution 3, p = 1 and p = cos 2x: relative difference 1·10⁻⁸ at the end, at most 2.3·10⁻⁷ at the four compared times. Solutions 1, 2, (3,2), and (6,1) agree to 5·10⁻⁷, solution 5 to 2·10⁻⁶. The growth rate of (1.2) for solution 1 is 2.674101; an independent claimed enclosure is [2.674040, 2.674115] ([CT] Section 8). On stored solutions B/x < 1 holds on a part of the plateau at some times, so rays can move outward there for a while.

> **Proposition 1 [PROVED HERE].** *On an exact plateau (θ² = a = 1, σ = 0, B/x constant): k̃ = 8w/x−5. So k < 0 for w < 5x/8, although θ² = 1 > 2m/r = ½. After removal of the 2m/r term, k̃+3a = 8w/x−2 is still negative for w < x/4.*
> *Proof.* B ∝ x gives m̂ = 2θ(1−w/x), c₂ = 2(−3θ+θ³) = −4θ, V = Bθ/x is constant, so Q_V = 0. Hence k̃ = 6−3−8(1−w/x). ∎

*Consequences.* (i) θ² ≥ 2m/r is necessary for k ≥ 0 and not sufficient. (ii) Condition (P) of [CE] Theorem 4 fails on every long plateau, so it cannot be used "outside the passage" for a background with a plateau. This agrees with the table in [CE] Section 2 (first k < 0 near 0.9ρ_c at the median phase).

**Which term is negative at the largest value [NUMERICAL]** (`frame.py`). The maximum of Q1 is at x = 0.8ρ_c in each case, while the zero of θ is in the core. Row integrals there:

| solution | 1 | 2 | 3 | 4 | 5 | (3,2) | (5,1) |
|---|---|---|---|---|---|---|---|
| sup of Q1 | 21 | 29 | 34 | 36 | 36 | 30 | 27 |
| 3((1+a)θ²−a) | +1.7 | +3.1 | +3.5 | +5.1 | +5.0 | +2.9 | +1.7 |
| c₂m̂ | −9.1 | −13.4 | −16.2 | −16.0 | −17.1 | −14.1 | −10.5 |
| Q_VM̂ | −13.3 | −18.1 | −20.6 | −23.8 | −23.2 | −18.7 | −17.8 |
| of these, the 2m/r term alone | −1.9 | −2.6 | −3.0 | −3.3 | −3.4 | −2.7 | −1.6 |

The terms with ∂_x of the background dominate. No bound of 2m/r controls them.

---

## 2. The budget on the stored solutions

`budget.py`, `logs/b_*.log`. Passage = the interval of time in which θ² < 2m/r somewhere on x > 0.02ρ_c. b(1) = ∫sup_x Q1 dt over the passage: the relative norm with weight 1, which already contains the length of the support of the kernel. Time unit t; for zero drift per half period H, for drift per period.

| background | H | sup 2m/r | duration: θ² < 2m/r; zero of θ | median length of the region θ² < 2m/r in log x | b(1), passage | b(1), whole | the 2m/r term alone: passage; whole | negative part left after its removal, passage |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.72 | 0.533 | 1.72 (always); 1.55 | 1.24 | 18.9 | 18.9 | 3.2; 3.2 | 16.8 |
| 2 | 3.85 | 0.550 | 3.38; 2.37 | 0.36 | 31.0 | 32.5 | 6.9; 7.7 | 26.9 |
| 3 | 5.66 | 0.548 | 3.75; 2.73 | 0.39 | 37.9 | 42.3 | 8.7; 12.0 | 32.7 |
| 4 | 7.51 | 0.548 | 4.08; 3.06 | 0.43 | 44.7 | 49.5 | 10.5; 16.3 | 38.5 |
| 5 (s5B) | 9.34 | 0.547 | 4.40; 3.37 | 0.51 | 51.5 | 56.4 | 12.3; 20.6 | 44.2 |
| 6 (t6c, **approximate**) | 11.13 | 0.547 | 4.71; 3.69 | 0.57 | 58.4 | 63.3 | 14.0; 24.8 | 50.0 |
| 7 (y7, **approximate**) | 13.00 | 0.547 | 5.02; 3.99 | 0.63 | 65.1 | 70.1 | 15.7; 29.0 | 55.7 |
| (2,1) | 3.94 | 0.550 | 3.43; 2.53 | 0.57 | 39.1 | 40.2 | 6.1; 7.0 | 35.2 |
| (3,1) | 4.58 | 0.552 | 3.18; 2.33 | 0.48 | 47.3 | 66.7 | 5.6; 8.0 | 43.8 |
| (4,1) | 5.15 | 0.553 | 3.04; 2.23 | 0.44 | 41.5 | 49.1 | 5.3; 8.8 | 37.9 |
| (3,2) | 9.23 | 0.549 | 5.39; 4.39 | 0.66 | 59.7 | 62.3 | 10.5; 16.8 | 53.2 |
| (5,1) | 5.65 | 0.553 | 2.95; 2.15 | 0.42 | 42.0 | 49.6 | 5.2; 9.5 | 38.6 |
| (6,1) | 6.09 | 0.553 | 2.89; 2.09 | 0.41 | 42.5 | 51.4 | 5.1; 10.2 | 39.2 |
| **K = 1/3** (interval 2) | – | 0.250 | 0; 0 | – | **0** | **0** | 0; 1.0 | 0 |
| loop ½·(solution 1) | 1.72 | 0.195 | always; 1.50 | 1.18 | 5.9 | 5.9 | 1.1; 1.1 | 5.2 |
| loop3 of DOMINATION | 1.72 | 0.549 | always; 1.59 | 1.33 | 378 | 378 | 3.2; 3.2 | 377 |
| loop of [CE], both labels | 1.72 | 0.546 | always; 1.59 | 1.26 | 95.9 | 95.9 | 2.8; 2.8 | 94.9 |

- *Second grids* (A) for 2, 3, 4, (3,2), (6,1): b(1) on the passage changes by at most 0.4 %.
- *Trend with the period.* sup 2m/r is constant (0.55). The duration grows by about 0.33 per solution, and b(1) by about 7 per solution. Outside the passage Q becomes small at some times (minimum over time of sup Q1: 1.5, 0.20, 0.006, below 0.001 for solutions 2 to 5) but its integral over this time is 1.5 to 5.0.
- *Another weight.* With the weight min(1,ρ_c/x) the numbers are larger (136 for solution 5 on the passage).
- *An exact lower bound for the 2m/r term.* At x = 1, Q_μ1 = 3a_C/2. So with weight 1 its budget is **at least (3/2)κ_mH**, κ_m = ⟨a_C⟩ [PROVED HERE, one line]. κ_m < 1 for each periodic solution ([CT] Proposition 1). This number grows without bound with the period (3.8, 6.5, 9.3, 12.0, 14.7, 17.5 for solutions 2 to 7).

---

## 3. What a perturbation argument gives

Let E = C[0,1] with the pointwise order (or any ordered space with an order unit), U_P ≥ 0 the evolution family of P, Q(t) ≥ 0 bounded and strongly continuous, U the family of P−Q, U₊ the family of P+Q.

> **Theorem 2 [PROVED HERE].** *(i) (one-sided) Let e₀ > 0, e_P = U_P(·,0)e₀ > 0, Q e_P ≤ q e_P, and b = ∫₀^Tq dt. If m e₀ ≤ u₀ ≤ Me₀, M ≤ Rm, and b < 1/R, then (m−bM)e_P ≤ Uu₀ ≤ Me_P on [0,T]. The number 1/R is optimal.*
> *(ii) (reference solution) Let e(t) = U(t,0)e(0) > 0 on [0,T], Qe ≤ q e, b = ∫₀^Tq dt. If |u₀−c e(0)| ≤ ρ c e(0), then |U u₀−c e| ≤ ρe^{2b}c e. So the image is positive if ρe^{2b} < 1. The cone {|u−ce| ≤ ρce for some c ≥ 0} has projective diameter Δ with ρ = tanh(Δ/4). So the condition is*
> (3.1) **b < ½ log coth(Δ/4).**
> *Proof.* (i) As long as Uu₀ ≥ 0, Duhamel's formula gives Uu₀ ≤ U_Pu₀ ≤ Me_P. Put this into Uu₀ = U_Pu₀−∫U_PQUu₀ds. Since U_P(t,s)Q(s)e_P(s) ≤ q(s)e_P(t), Uu₀ ≥ (m−bM)e_P > 0, so positivity is not lost before T (Uu₀/e_P is bounded below by a positive number, and short-time changes are small relative to e_P). *Optimality:* take two components, P = 0, u₁′ = 0, u₂′ = −q u₁, u(0) = (M,m). Then u₂(T) = m−bM.
> (ii) Termwise in the Dyson series, |Uv| ≤ U₊|v|. The function g = e^{2∫q}e satisfies g′ = (P−Q)g+2qg ≥ (P+Q)g, so U₊e(0) ≤ g. Apply both to v = u₀−ce(0). The extreme quotients of two elements of the cone are (1−ρ)/(1+ρ) and its inverse, so Δ = 2log[(1+ρ)/(1−ρ)]. ∎

*This is the place of the small projective diameter.* Part (i) shows that the cone cannot help beyond b < 1 if only P is known. Part (ii) allows b > 1 because one exact solution e is known to stay positive. The gain is only logarithmic in Δ.

> **Theorem 3 (conditional form of (H1)) [PROVED HERE as an implication; its hypotheses are not satisfied, Section 4].** *Let the background be H-periodic up to sign, and let e be a solution of (1.1) of [CE] with e(t) > 0 on [0,1] for all t, with e/sup e bounded below, and e(t+H) = λe(t). Let the period be [t₁,t₂] ∪ [t₂,t₁+H], and assume*
> *(a) 2m/r ≤ μ₀ < 1 on [0,1];*
> *(b) Qe ≤ qe on [t₁,t₂] with ∫q dt = b;*
> *(c) k ≥ c₀xw on [t₂,t₁+H]. Let η < 1 be a number such that osc(Lu/Le) ≤ η osc(u/e) for the solution operator L of that interval (osc = max−min);*
> *(d) e^{2b}[η+(1−η)ρ] < 1 for some ρ ∈ (0,1).*
> *Then the cones 𝒞 = {|p−ce| ≤ ρce, c ≥ 0} are strictly invariant over one period with uniform margin, so (H1) holds in the norm sup|p| at the phase t₁, and at the other phases for the images.*
> *Proof.* After the passage |p−ce| ≤ ρ′ce, ρ′ = ρe^{2b}. L is positive, so p/e stays in [c(1−ρ′),c(1+ρ′)], and its oscillation is at most 2ηρ′c. Its midpoint is at least c(1−ρ′+ηρ′). So the new ratio is at most ηρ′/(1−ρ′+ηρ′), which is < ρ exactly by (d). The inequality is strict and e is an order unit equivalent to 1, so a ball of relative radius ε₁ fits. The lower bound of the norm follows from p ≥ (1−ρ)ce. ∎

*Which hypotheses concern the background only:* (a), (c). In (c) a number η exists by Step 1 of [CE] Theorem 4 if the interval is long enough: for 0 ≤ v ≤ e one of v and e−v has at least half of the integral of e. (b) contains one reference solution. **For each period (d) needs ηe^{2b} < 1**: contraction outside the passage must exceed the loss e^{2b}.

*Narrow perturbations.* There is no conflict with [FP] Theorem A. A jump of τ of height ε and width w has p of size ε/w, so it is outside 𝒞 for small w. In the variable p a narrow peak keeps its sign along its ray; it is reversed only relative to the factor sign θ that the cones of [FP] contain. The reversal appears here as Proposition 4.

---

## 4. Decision

### 4.1 No reference solution stays positive

> **Proposition 4 [PROVED HERE].** *Let 𝒰 be the half-period map (period map for drift) in a frame that has the period H, on a space where its leading multiplier z₁ is simple and larger in modulus than all other spectrum, with eigenvector v and left functional β. Let K be a closed cone, K ∩ (−K) = 0.*
> *(i) If z₁ < 0, no u with β(u) ≠ 0 satisfies 𝒰ⁿu ∈ K for all large n. (ii) If z₁ > 0, such a u exists only if v or −v lies in K; if the evolution stays in K at all phases, the mode lies in ±K at all phases.*
> *(iii) Let K be the order cone and λ_P the growth rate of U_P. If some solution of rate λ₁ = log|z₁|/H stays ≥ 0, then λ₁ ≤ λ_P.*
> *Proof.* (i), (ii) 𝒰ⁿu/|z₁|ⁿ−(sign z₁)ⁿβ(u)v → 0, and K is closed. (iii) 0 ≤ Uu ≤ U_Pu by Duhamel's formula. ∎

The frame can be any time-dependent bounded change of variable or label rule built from the background by expressions even in h, and Q can be any splitting. So (i) does not depend on the constants or on the choice of P and Q. **For zero drift with negative leading multiplier a fixed order cone is excluded; the bound 2m/r < 1 cannot change this [REFUTED as a target].** Theorem 3 is empty there.

**Numerical inputs** (`rates1.py`, `budget.py`):

| solution | 1 | 2 | 3 | 4 | 5 | (2,1) | (3,1) | (4,1) | (3,2) | (5,1) | (6,1) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rate of P−Q (the true flow) | 2.6741 | 2.8767 | 3.0911 | 3.2121 | 3.2898 | 2.564 | 2.451 | 2.373 | 2.556 | 2.317 | 2.276 |
| rate of P | 2.3937 | 2.7860 | 3.0550 | 3.1987 | 3.2868 | 2.393 | 2.364 | 2.330 | 2.512 | 2.301 | 2.276 |
| rate of P+Q | 3.462 | 3.232 | 3.345 | 3.412 | 3.455 | 3.272 | 3.082 | 2.950 | 2.877 | 2.856 | 2.785 |

- *Sign.* The leading multiplier of P−Q is negative and that of P is positive for solutions 1 to 5 (computed here, two to eight half periods).
- *(iii)* excludes a positive leading solution for solutions 1 to 5, (2,1), (3,1), (4,1), (3,2), (5,1). The excess λ₁−λ_P falls: 0.280, 0.091, 0.036, 0.013, 0.003 for solutions 1 to 5. The value for solution 5 is small, for (6,1) the difference is −0.0004, and for the approximate solutions 6 and 7 it is −0.003 and −0.007 (3.345 against 3.348, 3.373 against 3.380). So (iii) gives nothing for these three, and it cannot be expected to help for long periods. *The remaining cases are covered by (i) and (ii):* for (3,2), (5,1), and (6,1) the mode modulo V has one sign of p at 40 %, 37 %, and 46 % of the phases only ([CE] Section 2, `exact.log`).
- *How long a solution can stay positive* (linear programs over positive combinations of 70 smooth splines, max/min of the coefficients ≤ R, started at the beginning of the passage):

| solution | 1 | 2 | 3 | 4 | 5 | (3,2) | (5,1) | (6,1) |
|---|---|---|---|---|---|---|---|---|
| passage | 1.72 | 3.38 | 3.75 | 4.08 | 4.40 | 5.39 | 2.95 | 2.89 |
| p = 1 at the start: positive until | 0.17 | 0.29 | 0.28 | 0.19 | 0.23 | 0.22 | 0.14 | 0.15 |
| best, R = 10² | 1.98 | 1.83 | 1.56 | 1.50 | 1.40 | 1.85 | 1.70 | 1.67 |
| best, R = 10⁴ | 3.40 | 3.66 | 2.83 | 2.63 | 2.57 | 3.23 | 5.65 | 6.09 |

For the approximate solutions 6 and 7 the four values are 4.71, 0.28, 1.39, 2.50 and 5.02, 0.33, 1.30, 2.28. So for solutions 3 to 7 and (3,2) no tested positive datum survives even one passage, and the time becomes shorter with the period.

### 4.2 The inequality itself

| solution | Δ of [CC] | threshold (3.1) | b(1), passage | 2m/r term alone |
|---|---|---|---|---|
| 3 | 0.149 | 1.64 | 37.9 | 8.7 |
| 4 | 0.088 | 1.91 | 44.7 | 10.5 |
| 5 | 0.073 | 2.00 | 51.5 | 12.3 |
| 6 (approx.) | 0.061 | 2.09 | 58.4 | 14.0 |
| 7 (approx.) | 0.059 | 2.11 | 65.1 | 15.7 |
| (3,2) | 0.0012 | 4.05 | 59.7 | 10.5 |
| (5,1) | 0.064 | 2.07 | 42.0 | 5.2 |
| (6,1) | 0.083 | 1.94 | 42.5 | 5.1 |

- **The condition fails by factors 15 to 31.** With the 2m/r term alone it would fail by factors 2.5 to 7.4. The threshold is generous: the diameters of [CC] belong to a cone for N in the quotient by the shift, not to a cone of the order p ≥ 0. No cone of the order p ≥ 0 with such a diameter is known.
- *Can a better weight e help?* For an H-periodic positive reference, Theorem 2 (ii) gives U₊e ≤ e^{2b}λe over a period. So **2b ≥ (λ_{P+Q}−λ₁)H for every e** [PROVED HERE]. The right side divided by 2 is 0.68 (solution 1, from the table), 0.68, 0.72, 0.75, 0.77 (2 to 5), 0.79 and 0.81 (6 and 7, approximate), and 1.39 to 1.55 (drift). So this bound does not exclude a good weight; the excess of b(1) comes mainly from the weight 1. What excludes it is 4.1: no positive e exists.
- *On the passage alone* the smallest G with U₊e ≤ G Ue at its end, over all e in the linear programs that stay positive (R = 10⁴): log G = 1.05, 3.05 for solutions 1, 2; 2.23, 2.52 for (5,1), (6,1); no admissible e for 3 to 7 and (3,2). The admissible value at Δ = 0.064 to 0.083 is log coth(Δ/4) = 4.1 to 3.9. So for (5,1) and (6,1) one passage alone is not excluded by this test; the whole period is, by 4.1.
- *Spectral radius of the Neumann series.* On a finite interval of time U_PQ is a Volterra operator in time, so its spectral radius is 0 and gives no condition. For the periodic problem at growth rate s > λ_P let N_s = (∂_t−P+s)⁻¹Q. As in the proof of Theorem 4.1 of Arendt (Section 5), r(N_s) < 1 for s > λ_{P+Q}, and r(N_s) ≥ 1 for λ_P < s ≤ λ_{P+Q}. At s = λ₁ we have λ₁ < λ_{P+Q} in all cases, by 0.12 to 0.79. So the alternating series does not converge at the rate of the mode [outline of the proof; rates NUMERICAL].

**Which factor is too large.** Not 2m/r (it is at most 0.55) and not only the duration (1.7 to 5.4). The strength is too large: sup Q1 = 21 to 39 while the zero of θ is in the core, from the terms with σ and V_x. The support of the kernel is all of (0,x), which adds the factor ∫w dw = x²/2 already contained in the numbers.

### 4.3 Other variables and labels [NUMERICAL, except the formula]

1. **The sign on the diagonal can be repaired.** Put u = p+λ(t,x)x⁻²∫₀^xwp dw. The kernel of the equation of u next to the diagonal is
 > (4.1) 3((1+a)θ²−a)+(1−a)λ+(x/B)Dλ [PROVED HERE].

 *Proof.* For the transport part, [D,x⁻²∫w·] has the kernel 2B(x)w/x³−B(w)(1+a(w))/x², with the diagonal value (B/x²)(1−a). The term with Dλ has the kernel (Dλ)w/x². All other terms vanish on the diagonal. ∎
 So λ can be found along ingoing rays such that the diagonal is ≥ 0 at every zero of θ. **The obstruction of [CE] Theorem 2 (ii), (iii) depends on the variable**, as weak point 3 of [CE] says. With the source max(0,3a−3(1+a)θ²), λ is bounded (0 to 2.1). But the budget falls only from 18.7, 32, 42, 49, 56 to 17.1, 29, 37, 43, 48 for solutions 1 to 5 (whole half period). The negative terms away from the diagonal remain. By Proposition 4 no λ removes them for zero drift. (The choice "diagonal exactly 0" gives λ of both signs, and its numerical inversion failed; no statement uses it.)
2. **Another label.** With the label k(t,x_g) = 0 the V_x term becomes V_x(x)[M_w(x)1_{w<x}−M_w(x_g)1_{w<x_g}]. With the best x_g at each time the budget is 10.3, 17.8, 24.8, 31.1, 37.3 for solutions 1 to 5, and 25 to 34 for (3,2), (5,1), (6,1). Without any V_x term it is still 10.0 to 24.6 (`label.py`). This is a gain of 33 to 50 %, against a needed factor of 15 or more.

---

## 5. Theorems from the literature

**Resolvent positive operators.** Arendt, "Resolvent positive operators and integrated semigroups", Semesterbericht Funktionalanalysis Tübingen, summer 1984 (author's page, text opened by machine reading of a scan). [CITED] *Definition:* A is resolvent positive if (w,∞) ⊂ ρ(A) and R(λ,A) ≥ 0 for λ > w. *Theorem 4.1:* A resolvent positive, B: D(A) → E positive; there is γ ∈ (0,∞] with A+αB resolvent positive for 0 ≤ α if and only if α < γ, and s(A+αB) increases in α. The proof uses α r(BR(λ,A)) < 1. The space has a generating and normal cone. The 1987 article (Proc. London Math. Soc. (3) 54, 321–349) could **not** be opened; I do not quote it.
- *Continuous analog of an M-matrix.* This theory covers A+B with B ≥ 0. Our operator is P−Q. A matrix with a negative off-diagonal entry never generates a positive semigroup. The same here [PROVED HERE]: if k(t₀,x,w) < 0 at one point w < x, a narrow positive datum near w gives p(x) ≈ δt(B/x²)k∫p dw < 0 after a short time δt. So the hypothesis fails at every phase where Q ≠ 0. The theorem applies to P+Q and gives λ_P ≤ λ_{P+Q}, which the table confirms. It is an upper bound of the flow only.

**Eventually positive semigroups.** Daners, Glück, and Kennedy, arXiv:1511.05294 (J. Differential Equations 261, 2016; text opened). [CITED] *Theorem 5.2:* let (e^{tA}) be a real C₀-semigroup on a complex Banach lattice E, σ(A) ≠ ∅, the peripheral spectrum finite and consisting of poles, u quasi-interior, e^{t₀A}E ⊂ E_u for some t₀. Then "individually eventually strongly positive with respect to u" is equivalent to: e^{t(A−s(A))} is bounded, s(A) is a dominant spectral value, and its spectral projection satisfies P ≫_u 0.

| hypothesis | here |
|---|---|
| autonomous semigroup | **fails**: periodic coefficients. For the powers of one period map the needed direction is elementary (Proposition 4: 𝒰ⁿf/z₁ⁿ → β(f)v) |
| e^{t₀A}E ⊂ E_u | not an obstacle: on C[0,1] with u = 1, E_u = E, and the authors say that the condition is then automatic. The lack of smoothing matters in L^p |
| peripheral spectrum: poles | holds as in [CT] Proposition 2, above the essential rate |
| s(A) dominant and real; projection ≫ 0, so eigenvector ≫ 0 | **fails**: z₁ < 0 for zero drift; the mode changes sign in p for the tested drift solutions |
| conclusion | individual: the time depends on the datum. (H1) needs a uniform time |

- **It does not apply.** It would also give nothing new: its spectral hypothesis (simple dominant multiplier, positive eigenvector and functional) is the content of (H1) by [RD] Lemma 1 (ii).
- *Closest example in that paper:* Theorem 9.8, transport on a network with a negative mass transition. The semigroup is "individually asymptotically positive, but not positive". The dominant value 0 with positive eigenvectors is found by a direct computation, not from smallness.
- *Perturbation:* Daners and Glück, arXiv:1703.10108 (read through a page extraction). Small positive perturbations preserve eventual positivity under additional assumptions (Theorem 4.2); large ones can destroy it (Example 2.1). There is no statement for a large negative perturbation such as Q.
- *Cones in finite dimension:* arXiv:2303.07809 (read through a page extraction): for e^{tA} on ℝⁿ with a general cone, eventual positivity is equivalent to a dominant, geometrically simple s(A) with interior eigenvectors of A and A′.
- *Time-dependent or periodic versions:* **none found.** Glück's survey arXiv:2202.10133 (page extraction) restricts itself to "linear autonomous evolution equations".

---

## 6. Does "not enclosed" do real work?

**No.**
1. *It is automatic in the region.* The cones live on the past cone of the first singular point. There 2m/r < 1 holds for every solution with a regular center, enclosed or not. For K = 1/3 (enclosed) 2m/r ≤ ¼, less than for the echoing solutions. The expected failure of the control does not occur: K = 1/3 has Q = 0 and passes with b = 0. This is correct, since (H1) holds for K = 1/3 with rate 1 ([CE] Theorem 4). The difference between the two cases is not in the budget; it is in the growth, "E₁ is not in the cone".
2. *What the bound gives.* 2m/r ≤ μ₀ < 1 bounds Q_μ1 by (3μ₀/(2(1−μ₀)))·sup B/x at each time. It does not bound the duration, and it does not bound the terms c₂m̂ and Q_VM̂, which contain most of the negative part.
3. *Does the proof fail if 2m/r reaches 1?* Yes, but only in a technical sense [PROVED HERE]. On C, (log(1+a_C))′ = a_C−κ_C² ([CT] Lemma 1). So ∫a_C dt ≥ log[(1+a_C(t))/(1+a_C(0))], which tends to ∞ if 2m/r → 1 on C. Then ∫Q_μ1 dt at x = 1 diverges, and hypothesis (b), with the weight 1, is void for the 2m/r term. All stored backgrounds, controls included, are far from this case. So the failure does not distinguish enclosed from not enclosed solutions.

---

## 7. What follows for the next attempt
- For zero drift the cone field must satisfy K(t+H) = −K(t) and must turn continuously through the passage. A fixed order with a correction term is excluded. Theorem 2 stays valid for a moving order: replace p by R(t)p with R(t+H) = −R(t), R invertible. Then P and Q must be computed in that frame. [OPEN: no R(t) is known. An R(t) that uses the computed mode would be circular.]
- The two-sided cones of [CT] and [CC] are of this type, because the sign of m changes with h.
- A bound of the integrated term must use σ and V_x in the core. So the interior equation of the core enters, not the bound 2m/r < 1.

## 8. Weak points and search record
1. One author, no second reader. Check first: Theorem 2 (ii) (domination and g), Theorem 3 (d), and (4.1).
2. No enclosure. The rates of P and P−Q for solution 5 differ by 0.003, and for (6,1) by −0.0004; I do not use the sign of the second difference. The rates of solutions 1 to 5 are converged over 3 to 8 half periods, the others come from the second (half) period of one run.
3. The linear programs use 70 splines and sampled times (81 per two half periods). They test smooth data only, and "no positive solution" is a statement for R ≤ 10⁴ in this class. The structural exclusion does not depend on them.
4. b(1) uses the weight 1 and one other weight. The best weight was not computed; 4.2 gives the lower bound. Since no positive periodic e exists, I did not optimize.
5. The gap hypothesis of Proposition 4 in the norm sup|p| is taken from [CT] Proposition 2 (proved there on W^{j,p}). I did not write out the transfer to C¹.
6. Theorem 3 is empty for zero drift, and its hypothesis (c) fails on a plateau. I state it because it answers the task and shows the correct form of the budget condition.
7. Solutions 6 and 7 are approximate backgrounds (`t6c`, `y7`). They enter as a trend only, with the rates from the second half period of one run. The sign of λ₁−λ_P for them can be an effect of the background error. The sign of their leading multiplier was not computed here.
8. The logarithmic grids of `frame.py` and `label.py` start at 0.03 min ρ_c; the budgets for p agree with `budget.py` to 1.5 %.

**Search record (2027-01-01).** Eight web searches (eventual positivity, Arendt 1987, non-autonomous versions twice, delay equations with negative coefficient, negative perturbation of a positive semigroup with a projective metric, dominated Dyson–Phillips series, positivity methods in critical collapse); arXiv interface, three queries ("eventually positive" with nonautonomous: 0; with evolution families: 0; "eventual positivity" with periodic: 7 hits, the six listed are unrelated). *Seen in summaries only:* a known sharp constant for x′(t) = −c x(t−δ) (positive solutions exist exactly for cδ ≤ 1/e), which shows that a threshold of order 1 is natural; Seifert and Wingert on perturbation of positive semigroups (arXiv:1307.4697). *Not opened:* Arendt 1987; Voigt; Győri and Ladas. No GitHub or Zenodo search was made. Domination |U| ≤ U₊ and comparison with a supersolution are standard. **No novelty is claimed.** No copy of a paper is stored.

## 9. Files (`positive_split/`; run inside with `../.venv/bin/python`)
`ker.py` (operators T, K, Q, Q_μ and the full Jacobian on the nodes), `check.py` (Section 1), `budget.py` (Section 2, rates, linear programs; `run.sh`), `rates1.py` (multipliers and signs), `frame.py` (terms at the maximum; change of variable), `label.py` (labels), `thm.py` (Theorem 2 and inequality (d) on random matrices; all pass). Copies: `state.py`, `cone_kernel.py` (from `cone_from_equation/`). Backgrounds are read from `cone_long_period/st/`, `center_tools/st/`, and the loops from `domination/data/` and `cone_from_equation/data/`. `logs/`: all numbers. `data/`: cache, emptied; the scripts write it again.

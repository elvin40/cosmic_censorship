# Formulas for the direct and the adjoint solution on the plateau and in the front (2027-01-01)

> **Review (2027-01-01).** See `REVIEW_PLATEAU_ASYMPTOTICS.md`. The chain closes in an independent implementation for solutions 3 to 6 (and the approximate 7) with both axes; the published step constants are too small, on the safe side, and weak point 7 is refuted. The wall condition and the clock change hold. The Airy-Robin reduction holds only as a formal leading order: the exact frozen operator gives first numbers 0.79 to 1.15, not 1.11 to 1.21, and the gap constant 1.75 belongs to the rejected Dirichlet condition. Theorem 2 needs added hypotheses, and its hypothesis (ii) fails at the computed periods by factors 1.4 to about 20. "Formulas" means numerical eigenfunctions of the frozen core, not closed expressions. There are 11 free choices against four converged solutions; 45 variants all close for solutions 3 to 6.

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. In the spherically symmetric Einstein-scalar model, for long zero-drift periods the proof of a growing mode is reduced (numerically, with non-decaying margins) to a piecewise quadratic cone field. The first open line was: replace two solutions of the linear flow (a direct solution R and an adjoint solution L), which define the moving cone on the plateau and in the front, by explicit formulas with an error bound uniform in the period.

**Test demanded by REVIEW_QUADRATIC_CHAIN (error of the formulas in the front, converged solutions 4, 5C, 6A, 6B).** *The error is small. It is not shown to tend to 0.*
- R: with the coefficients at one time, 0.076, 0.040, 0.042 (solutions 4, 5, 6) and 0.039 (7, approximate) at 80 % of the plateau of the core. It falls up to solution 5 and then stays level. With averaged coefficients it does not fall: 0.070, 0.069, 0.087, 0.096.
- L: 0.230, 0.216, 0.205, 0.193. It falls by 5 to 6 % per solution. This is slower than 1/H.
- So condition (3) of the review, errors o(1/H) per unit time, is **not met**: the errors per unit time are about 0.5/H to 1/H. They are absorbed by the contraction, which is 4 to 8 times larger for R and 2 to 3.5 times larger for L. The line is closed numerically in this form, and a proof must use the contraction.

**Result.**
1. **Why the Bessel formula for L failed: the boundary condition at the core is wrong.** Total reflection (a zero of the mass perturbation at X ≈ 1) is not what the regular core does. The frozen self-similar core with drift k has an effective wall at log X = δ(g), g = (k−1)/(k+1). The computed δ is −3.7 to −12 for 0.17 ≤ g ≤ 0.6. This is much longer than the boundary layer (width 0.5 to 1.7 in log X). So at all computed periods the condition is nearly of Neumann type. A second error is the missing finite distance to the next front [NUMERICAL].
2. **The Airy number 2.338 must be replaced.** The boundary layer satisfies an Airy equation with a Robin condition. Its first number is a = 1.11 to 1.21 for solutions 3 to 7, near the first zero 1.0188 of Ai′. It tends to 2.338 only when H^{1/3} ≫ |δ|, that is, for H far above 10³ [formal derivation; δ(g) computed from an ODE, nothing fitted].
3. **Formulas R₀, L₀** that use only ρ_c, g, and dg/ds: the leading direct and adjoint eigenfunctions of the frozen core with a slowly varying potential. They contain the core exactly and the Airy layer automatically.
4. **The front needs no new solution.** Between core and front the old plateau continues. Only the clock changes, by λ = (1+k₀)/(1−k₀z), k₀ = 1/√3, from the exact transition. This agrees with solutions 3 to 7 to 2.5 % with no constant.
5. **The cone chain closes with axis and weight both given by formulas,** in steps H/48, in an independent flow and on all grid functions. Cone constant 0.40 → at τ = −2: 0.33, 0.43, 0.58, 0.65, 0.66 (axis L₀) and 0.41, 0.60, 0.87, 0.92, 0.94 (axis R₀), solutions 3 to 7. The remaining window returns 0.92 to 0.98 (needed > 0.40). Before, every formula axis was lost for solutions 6 and 7.
6. **Rates.** The formulas give the growth over the plateau with an error of at most 0.17 in an exponent of 8.6 to 34. With *one* constant, the window factor of solution 5, the predicted rates are 3.135, 3.225, 3.336, 3.366 against 3.093, 3.213, 3.338, 3.371 (solutions 3, 4, 6, 7). Without this constant the rate is not predicted to order 1/H.

**Implication:** on the computed solutions the flow solutions b and v are no longer needed for the cone. The open part is now a perturbation statement: the background must converge to the scaling limit, faster than H^{−2/3}, and this requires the existence of the solutions. No case of WCC or SCC follows.
**Verdict: good** for the first open line (numerically closed, with a mechanism for the earlier failure); **bad** for the hope that the formula error tends quickly to 0; **neutral** for WCC and SCC.

One author (AI), one session, no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened), **NUMERICAL** (double precision, no enclosure), **HEURISTIC** (formal argument), **OPEN**, **REFUTED**. Scripts and logs: `plateau_asymptotics/`. [QJ] QUADRATIC_JOIN, [QP] QUADRATIC_PASSAGE, [RC] REVIEW_QUADRATIC_CHAIN, [FS] FAMILY_STRUCTURE, [SR] SPECTRAL_ROUTE, [CT] CONE_THEOREM.

**States.** Solution 3: s3B; 4: s4C; 5: s5C; 6: s6A, s6B (converged on two grids). Solution 7: b7, **approximate** (also y7). Solution 2 has no usable plateau: one step only.
**Notation.** p = ∂_xδh, label of the center, modulo V_x (exactly transported on these solutions). X = x/ρ_c, H = half period, τ = time after the zero of θ reaches ρ_c. "Plateau of the core": from the exit of the old zero through the center until the next zero is at X ≈ 3.2; fractions refer to its intrinsic length.

---

## 1. The limit problem

### 1.1 Plateau, core, and clock
On a region with a = 1, θ = ±1 one has B = λ(t)x. Put ds = λ dt and g = d log ρ_c/ds in the label moving with the plateau: **g = 1−B(t,0)/(λρ_c)**. Before the front λ = 1. From [CT] (1.3), differentiated as in CORE_REFLECTION (1.1):
> (1.1) p_t = (λ−1)x p_x+(2λ−1)p+3λJp, Jp = x^{−2}∫₀^x y p dy.
> (1.2) Adjoint for the pairing ∫Λp dx of [QJ], for λ = 1: Λ_t = −Λ−3x∫_x^1Λ(y)y^{−2}dy.

With y = e^{−t}x²p, V = 2log x, U = 2t (λ = 1) these are y_U = ¾∫^Vy dV′ and −L_U = ¾∫_V^0L dV′, Λ = 2xe^{−t}L. Both y and L satisfy W_UV = ¾W. [PROVED HERE, substitution.] A power X^{z−1} grows by
> (1.3) **λ(z) = 1+g(z−1)+3/(1+z)** per unit s, and the functional X^{−z} has the same number.

Its minimum over real z is the double root λ_e = 1−2g+2√(3g) at z_e = √(3/g)−1, with λ″ = 6(g/3)^{3/2}. This is the edge in [QP] Proposition 2.

**The frozen core.** h = (1+g)s+F(X), σ = XF′, W = B/(λx):
> (1.4) σ(W−1+g) = 1+g−aWθ, θ_y = σ−θ, [log(1+a)]_y = θ²−a, [log(XW)]_y = a, y = log X, XW → 1−g at X = 0.

*Derivation [PROVED HERE].* Insert the form into [CT] (1.1). The constant 1+g is forced by the plateau a = θ = σ = W = 1 at infinity. So there is one regular solution for each g, no free number. k = (1+g)/(1−g).
*Check* (`coredef.log`) [NUMERICAL]. Largest error of θ and a on X < 2.5 against the stored solutions, at 50 % of the plateau: 0.046, 0.047, 0.037, 0.029, 0.029 for solutions 3, 4, 5, 6, 7. Times H: 0.26, 0.36, 0.34, 0.32, 0.37. **So the core follows the frozen family with an error of about 0.35/H.**

### 1.2 The true boundary condition: the scattering length of the core
At the rate λ_e the linearized equation on the frozen core has one solution P regular at X = 0. The exponent z_e is a double root of (1.3), and the coefficients converge to their plateau values, so
> (1.5) **P = A X^{z_e−1}(log X−δ(g))+o(X^{z_e−1}).** [PROVED HERE up to the exponential approach to the plateau, which is NUMERICAL]

δ(g) is the position of an effective wall. Total reflection at the core, used in [QP], [FS], [SR], means δ ≈ 0.

| g | 0.10 | 0.145 | 0.17 | 0.20 | 0.25 | 0.30 | 0.40 | 0.50 | 0.60 |
|---|---|---|---|---|---|---|---|---|---|
| k | 1.22 | 1.34 | 1.41 | 1.50 | 1.67 | 1.86 | 2.33 | 3.00 | 4.00 |
| **δ(g)** | 0.84 | 19.7 | −6.43 | −4.01 | −3.73 | −4.18 | −5.91 | −8.51 | −11.9 |

(`scatter.py`, ODE, two end points agree in four decimals) [NUMERICAL, no fit]
- **δ is large and negative on the range that the solutions use** (g from 0.60 down to about 0.15).
- **1/δ changes sign at g = 0.150 (k = 1.35).** Below this value the frozen core has one discrete rate above the edge: 1.9908 at g = 0.13 (edge 1.9890), 1.9113 at g = 0.10 (edge 1.8954), 1.8577 at g = 0.08 (edge 1.8198) (`asym.log`). The stored solutions reach g ≈ 0.15 only when the front is at X ≈ 3. If the limit curve of [FS] has a part with g < 0.150, the limit of the leading rate is larger than the value of Theorem A there, by at most this small difference. OPEN.

### 1.3 The boundary layer: an Airy equation with a Robin condition
Let g vary slowly, g′ = dg/ds < 0. Write p = e^{∫Λ}X^{z_e(g)−1}φ(ξ,s), ξ = log X. The time derivative of z_e gives a linear potential. To leading order
> (1.6) φ_s = ½λ″(φ_ξξ−κ³ξφ), κ³ = 2|g′ z_e′(g)|/λ″, φ_ξ(0)/φ(0) = −1/δ. **[HEURISTIC: formal expansion, no remainder estimate]**
> (1.7) **Λ = λ_e(g)−a·½λ″κ², κ Ai′(−a) = −Ai(−a)/δ.**

The adjoint has X^{−z_e} and the *same* equation, backward in time. So L₀ and R₀ have the same Airy factor.
- *Turning point:* ξ = a/κ, at the distance O(H^{1/3}) from the core in log X. In the flat (U,V) plane this is the layer of relative width H^{−2/3} at the core curve. The longest timelike path runs along this curve, as for creeping waves.
- *Consistency [PROVED HERE, algebra].* ½λ″κ² = (√3/4)^{1/3}g^{−1/2}|g′|^{2/3}. On the hyperbola g = Z²/(3U²) this is 2^{−1/3}Z^{1/3} per unit of log U. So for δ = 0 (1.7) gives ν = Z−2.338(Z/2)^{1/3}, the expansion of the first zero of J_ν in [SR], and for 1/δ = 0 that of J_ν′ with 1.0188. Both agree with DLMF 10.21.40 (coefficients 1.8557571 = 2.338/2^{1/3} and 0.8086165 = 1.0188/2^{1/3}).
- *Size.* For κ|δ| = 10, 5, 3, 1, 0.3: a = 1.11, 1.20, 1.30, 1.65, 2.06. κ falls like H^{−1/3}. For solutions 5 to 7, κ|δ| is about 5 to 10. So a = 1.65 needs H of order 10³, and the Dirichlet value is reached only far beyond. **The limit H → ∞ of the earlier reports is right in form and is not visible at computed periods.**

### 1.4 The uniform forms
**Local form.** Let 𝓛_g be the exact linearized operator at the frozen core in the variables (X,s).
> (1.8) (𝓛_g−g′z_e′(g)ω(X)) S_R = Λ S_R, ω = ½log(1+X²), S_L = the left eigenfunctional. **R₀ = S_R(X), L₀ = S_L(X).**

This is the composite of (1.5) and (1.6): core, matching region, and Airy layer in one function. It is a family of special functions with the two parameters (g,g′), and not a closed expression. g′ is replaced by its average with the kernel e^{−∫gap ds}, gap = 1.75·½λ″κ², over the past for R and the future for L. *The kernel is the first-order response of (1.6); derived, not fitted.*
**Distance to the end.** L does not see the time after the next front in the same form, so its Airy factor is not relaxed near the end. With a point source at the wall, the solution of (1.6) for δ = 0 is
> (1.9) φ(T,η) = Σ_n e^{−(a_n−a₁)T}Ai(η−a_n)/Ai′(−a_n), T = ∫½λ″κ²ds to the end.

I multiply S_L by φ/Ai(η−a₁) ("uniform"). Two free choices enter: the offset 1 in intrinsic time at the end, and the wall taken from the eigenvalue. They were not optimized; the offset 2 changes the cone constants by at most 0.02 (`chainOL2_*`). For R the same factor makes the result **worse** (it does not start from a point source), so R₀ is the local form.
**Relaxation.** The sum of the gap over one plateau is 1.75·T = 1.9 to 3.7 for solutions 3 to 7. It grows like H^{1/3}. So near each end, over a time of order H^{2/3}, no relaxed formula can be accurate. This is a property of the problem.

### 1.5 Which error was in the old formula for L
Error (sine of the angle) against b in the dual norm of the explicit weight, at 50 % of the plateau (`cmp_*.log`):

| solution | 3 | 4 | 5 | 6 | 7 (approx.) |
|---|---|---|---|---|---|
| Bessel, Dirichlet at X ≈ 1 ([QP]) | 0.998 | 0.996 | 0.992 | 0.988 | 0.982 |
| exact core and Airy layer (1.8) | 0.272 | 0.227 | 0.191 | 0.183 | 0.163 |
| with the distance to the end (1.9) | 0.131 | 0.143 | 0.131 | 0.129 | 0.124 |

- The functional b has its maximum at X ≈ 1. The Bessel formula vanishes there. **This is the main error: the boundary condition at the core.**
- The Bessel R is good near the entry only because R is large at X ≫ 1, where the condition matters less.
- The pairing and the boundary term at x = 1 are correct: L is constant in U on C, and no term is missing. REFUTED as causes.

---

## 2. The leading rate
In the frozen core frame d(log amplitude)/dt = λ(Λ+1)−1. μ = λ₁H = E+C, E = integral over the plateau of the core between two reference times (minimum of ρ_c plus 1.4; zero of θ at X = 3.5), C = factor of the remaining window of fixed intrinsic length.

| (`ratefix.log`) | 3 | 4 | 5 | 6 | 7 (approx.) |
|---|---|---|---|---|---|
| μ computed | 17.511 | 24.114 | 30.722 | 37.371 | 43.960 |
| μ−E: edge λ_e only | 8.95 | 8.96 | 8.89 | 8.80 | 8.71 |
| Dirichlet, a = 2.338 | 10.95 | 11.92 | 12.55 | 13.00 | 13.43 |
| Robin (1.7) | 9.93 | 10.41 | 10.67 | 10.83 | 10.97 |
| eigenvalue of (1.8) | 9.70 | 10.10 | 10.35 | 10.44 | 10.63 |
| **(1.8) with the first-order amplitude term** | **9.09** | **9.24** | **9.33** | **9.35** | **9.39** |

- A correct formula gives a constant in the limit. **The last row levels off; the Dirichlet row does not.** The amplitude term is −∫⟨S_L,∂_sS_R⟩/⟨S_L,S_R⟩ beyond the part in (1.8); derived.
- The edge alone also gives a nearly constant row, and it starts to fall. Two corrections of opposite sign cancel there. I do not use this.
- *Direct comparison* of E with the flow over the plateau (`rates_*.log`; other reference times): 8.68, 15.12, 21.05, 28.32, 34.27 against 8.64, 15.05, 20.93, 28.21, 34.11.

**Rates with C from solution 5 only:**

| | 3 | 4 | 6 (A; B) | 7 (approx.) |
|---|---|---|---|---|
| computed | 3.0925 | 3.2127 | 3.3375; 3.3378 | 3.3711 |
| **predicted** | 3.1354 | 3.2248 | 3.3354; 3.3357 | 3.3663 |
| the same with Dirichlet | 3.3751 | 3.2967 | 3.2974; 3.2975 | 3.3038 |

**C is not derived.** It is one number of the passage, computed from the flow of solution 5; using it is equivalent to using the rate of solution 5. So the task "no fitted constant" is met for the terms of order 1 and H^{−2/3}, and **not** for the term 1/H.

**Identification of c and δ in [SR] (4.1).** λ₁ = 1+L[c−a(c/2)^{1/3}H^{−2/3}]+D/H, L = log(2+√3).
- c = Z/H = 2.08 is read from the core curve of the background. It is measured and not derived.
- a is not 2.338 but 1.15 (1.7).
- D = L·δ_[SR] collects three terms: the wall position, −∫δ dz_e in the regime κ|δ| ≪ 1 (it depends only on the end values of g), the amplitude term, and C minus the plateau formula over the window.

| | 2 | 3 | 4 | 5 | 6 | 7 (approx.) |
|---|---|---|---|---|---|---|
| computed | 2.877 | 3.093 | 3.213 | 3.288 | 3.338 | 3.371 |
| D = 0, a = 2.338 | 2.469 | 2.757 | 2.925 | 3.036 | 3.116 | 3.176 |
| D = 0, a = 1.15 | 3.115 | 3.256 | 3.339 | 3.393 | 3.433 | 3.462 |
| D needed, a = 2.338 | 1.57 | 1.90 | 2.16 | 2.35 | 2.48 | 2.54 |
| **D needed, a = 1.15** | −0.91 | **−0.93** | **−0.95** | **−0.99** | **−1.06** | −1.19 |

With a = 1.15 the residual is nearly constant, and with 2.338 it is not. The limit 1+cL = 3.739 is unchanged. The fit of [SR] (c = 2.16 to 2.19) compensated the wrong a by a wrong c.

---

## 3. Comparison with the flow solutions
v = image of h_x, v_per = periodic leading mode, b = adjoint solution (density smoothed on 60 splines, as [RC] demands). R in L²(w)/V_x, L in the dual norm; w = formula weight of Section 5. Entries: sine of the angle (`cmp_*.log`).

| fraction of the plateau | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 |
|---|---|---|---|---|---|---|---|---|---|
| R₀ against v, solution 3 | 0.49 | 0.18 | 0.14 | 0.11 | 0.091 | 0.082 | 0.083 | 0.091 | 0.12 |
| 4 | 0.27 | 0.18 | 0.13 | 0.079 | 0.051 | 0.045 | 0.054 | 0.070 | 0.099 |
| 5 | 0.24 | 0.17 | 0.11 | 0.063 | 0.039 | 0.037 | 0.050 | 0.069 | 0.080 |
| 6 | 0.26 | 0.16 | 0.10 | 0.056 | 0.035 | 0.041 | 0.063 | 0.087 | 0.098 |
| 7 (approx.) | 0.26 | 0.12 | 0.08 | 0.042 | 0.036 | 0.051 | 0.072 | 0.096 | 0.12 |
| R₀ with g′ at one time, 4 | 0.24 | 0.22 | 0.21 | 0.12 | 0.060 | 0.048 | 0.054 | 0.076 | 0.14 |
| 5 | 0.26 | 0.26 | 0.15 | 0.085 | 0.056 | 0.041 | 0.037 | 0.040 | 0.059 |
| 6 | 0.32 | 0.23 | 0.10 | 0.067 | 0.044 | 0.034 | 0.034 | 0.042 | 0.053 |
| 7 (approx.) | 0.44 | 0.14 | 0.14 | 0.058 | 0.033 | 0.034 | 0.033 | 0.039 | 0.058 |
| L₀ against b, 3 | 0.25 | 0.23 | 0.24 | 0.25 | 0.25 | 0.26 | 0.26 | 0.28 | 0.36 |
| 4 | 0.20 | 0.20 | 0.23 | 0.26 | 0.26 | 0.26 | 0.24 | 0.23 | 0.26 |
| 5 | 0.15 | 0.19 | 0.22 | 0.23 | 0.24 | 0.24 | 0.23 | 0.22 | 0.25 |
| 6 | 0.15 | 0.19 | 0.21 | 0.23 | 0.24 | 0.24 | 0.22 | 0.21 | 0.26 |
| 7 (approx.) | 0.12 | 0.17 | 0.19 | 0.22 | 0.23 | 0.23 | 0.21 | 0.19 | 0.23 |

- s6A and s6B agree within 0.002.
- **R₀:** falls with the period on the first half. In the middle it levels off at 0.035. At the start v is far from every relaxed formula, since h_x is not the mode; against v_per the error is smaller by a quarter to a third.
- **L₀:** falls slowly with the period, about 5 % per solution. This is compatible with H^{−1/3} and does not show a limit 0.
- **In the flow weight II of [QJ] the error of L₀ is large** on the first 40 % (0.65 to 0.99 from solution 4 on). That weight decays so fast that it tests b at X ≫ 1, where b is exponentially small. The formula is not accurate there in the relative sense. In the formula weight this region does not matter.
- **Decision.** In the norm of the formula cone the errors stay below the margins (sin² ≤ 0.07 for L₀ at fractions 0.1 to 0.9 from solution 4 on, against cone constants 0.4 to 0.9). They are bounded. They are not shown to tend to 0.
- **Error per unit of intrinsic time** (one step of the flow against the next formula): R₀ 0.103, 0.064, 0.043, 0.036, 0.036 and L₀ 0.177, 0.149, 0.107, 0.089, 0.081 at 50 %. Times H: 0.58, 0.48, 0.40, 0.40, 0.47 and 1.0, 1.1, 1.0, 1.0, 1.1. So it is O(1/H). The gap there is 0.37, 0.39, 0.33, 0.29, 0.28. Error/gap falls: 0.28 to 0.13 and 0.48 to 0.29.

---

## 4. The front
> **Proposition 1 [PROVED HERE for the exact transition of LADDER 4.1].** *Let z = tanh(2k₀q) on C, k₀ = 1/√3. Then, with the old sign of θ equal to +1, θ_C = −(√3z+1)/(√3+z), and the plateau between core and front keeps a = 1, θ = 1 with*
> (4.1) **λ = B/x = ds/dt = (1+k₀)/(1−k₀z)**, *from 1 before the front to 2+√3 after it.*
> *Proof.* On C the null coordinate q−ξ is 0, so t = −log r_C = q−½log cosh(2k₀q). The old plateau has U = (1+k₀)(q+ξ)+const = 2(1+k₀)q, and s = U/2 on the old plateau. Differentiate. ∎

*Test without a constant* (`front.log`): largest relative difference 1.9, 2.4, 1.7, 2.3, 1.4 % for solutions 3 to 7. At θ_C = −0.98 (solution 7): 3.381 measured, 3.384 by (4.1).

**Consequences.**
- R and L behind the front are R₀(X;g,g′) and L₀(X;g,g′) with g = 1−B(t,0)/(λρ_c). There is no matching: plateau and front are one interval in s. The apparent negative d log ρ_c/dt during the front (down to −2.2) is an effect of the clock. In s the core continues to expand, with g from about 0.27 to 0.15.
- This explains why the front outside the core costs nothing ([QJ] 3.3).
- In front of the front (x near C) the direct solution has the other sign and the factor of MODECOUNT 7.1. R₀ has the wrong sign there. The weight is small there, and I did not include the factor. The matching of this far part is OPEN.
- Near the core the front itself (zero of θ at X < 3) is the passage. No formula is offered there: the error of L₀ rises to 0.46 to 0.60 and that of R₀ to 0.09 to 0.18 at the last node.

---

## 5. The cone chain with formulas
**Weight** w = X²(1+X²)^{−1}(1−x)·L₀/(X²/(1+X²))/R₀, both factors smoothed with width 0.15 in asinh X, normalized at X = 1, **plus 10⁻³X²(1+X²)^{−3}(1−x)**. The last term is a tail X^{−4} near C, as required by [RC]. **Axis** L₀ or R₀. Everything is computed from ρ_c, g, and dg/ds. b and v are not used.
**Chain.** First formula cone (intrinsic time 0.8 after the start of the plateau) → steps H/48 → last node before τ = −2 → remaining window of fixed length (about 3.9) as one map → first cone.

**Independent test** (`fdchain.py`, `fd_*.log`): flow of [RC] (finite differences, Runge–Kutta), **all grid functions**, no splines. Start 0.40.

| solution (grid points) | 3 (300) | 4 (360) | 5C (400) | 6A, 6B (440) | 7, b7 (480, approx.) |
|---|---|---|---|---|---|
| steps | 15 | 22 | 28 | 31 | 34 |
| **axis L₀:** at τ = −2 | 0.331 | 0.427 | 0.583 | 0.651, 0.651 | 0.663 |
| smallest on the way | 0.331 | 0.400 | 0.400 | 0.400 | 0.398 |
| threshold of the window | 0.059 | 0.060 | 0.052 | 0.048 | 0.040 |
| **back in the first cone (needed > 0.40)** | **0.962** | **0.955** | **0.948** | **0.926, 0.926** | **0.920** |
| **axis R₀:** at τ = −2 | 0.406 | 0.597 | 0.869 | 0.917, 0.917 | 0.940 |
| smallest on the way | 0.399 | 0.400 | 0.400 | 0.400 | 0.393 |
| threshold of the window | 0.119 | 0.160 | 0.187 | 0.200, 0.201 | 0.224 |
| back in the first cone | 0.978 | 0.973 | 0.971 | 0.955, 0.955 | 0.955 |

- Finer grids (440, 560, 600 points for 3, 5C, 6A): 0.327, 0.581, 0.647 (L₀) and 0.406, 0.867, 0.917 (R₀).
- **Trend.** The constant at τ = −2 rises with the period. The threshold for the axis L₀ falls, for R₀ it rises (0.12 to 0.22). The returned constant falls slowly (0.96 to 0.92). The distance threshold to delivered rises from 0.27 to 0.62 (L₀) and from 0.29 to 0.72 (R₀).
- **[QJ] "every moving cone whose axis is a formula at each time is lost for solutions 6 and 7" is REFUTED for the present formulas.** It is correct for those tested there.
- *This is not an overlap statement of Lemma B (i) of [RC].* The axis is not transported by the flow, so the chain can be lost, and it is lost in the variants below.
- *Extension into the front,* last time τ = −1.3 (`fdlate_*.log`): see Section 5.1.

**Variants** (own flow, 50 splines, `chain*.log`; spline values are higher than the values above for short periods):

| variant | result |
|---|---|
| local form of L (1.8) in weight and axis, no end factor, no offset | closes: 0.61, 0.75, 0.75, 0.72 at τ = −2 (3, 5, 6, 7) |
| g′ at one time in place of its average | closes for 3, 5, 6 with a dip to 0.22; **lost for 7** |
| explicit weight I of [QJ] with axis L₀ | 0.51, 0.59, 0.47, 0.27, 0.15: **fails in the trend** |
| explicit weight I with axis R₀ | lost from solution 4 on (run of the first version) |
| steps H/6 in place of H/48 | slightly larger constants, same picture |
| y7 in place of b7 | closes, 0.68 (L₀), 0.96 (R₀) |
| start from the exit cone {axis h_x, constant 0.4} | first formula cone 0.57, 0.46, 0.36, 0.27, 0.21 (L₀): **falls**; later values recover |
| finer element grid for 6A with 70 splines, axis L₀ | **lost at the first node**; axis R₀ passes. Not explained. The independent flow does not show it on 440 and 600 points |

- **The weak place is the conversion from the axis h_x.** It falls by about 0.09 per solution. The cycle avoids it, because the window goes directly into the first formula cone.
- *Control* (`chainpert_*.log`): h of solution 5 changed by cos(π·3t/H)sin(3x)/3 times 0.02 and 0.3. The chain is lost in both cases. V_x is then not transported exactly, so by [RC] the formal quotient is not meaningful, and I draw no conclusion. By [RC] a non-solution can pass. **Closing is no evidence for a mechanism of the field equation.**

### 5.1 The chain extended to τ = −1.3
The front is then at X ≈ 5 to 10. Start 0.40 (`fdlate_*.log`).

| solution | 3 | 4 | 5C | 6A, 6B | b7 (approx.) |
|---|---|---|---|---|---|
| last node τ | −1.26 | −1.28 | −1.39 | −1.35 | −1.42 |
| axis L₀: threshold < delivered | 0.056 < 0.284 | 0.045 < 0.392 | 0.041 < 0.530 | 0.035 < 0.547 | 0.032 < 0.555 |
| back in the first cone | 0.934 | 0.943 | 0.940 | 0.912 | 0.905 |
| axis R₀: threshold < delivered | 0.184 < 0.453 | 0.240 < 0.728 | 0.246 < 0.906 | 0.277 < 0.942 | 0.294 < 0.953 |
| back in the first cone | 0.967 | 0.970 | 0.969 | 0.952 | 0.952 |

The chain closes through most of the front. With the axis L₀ the front costs 0.04 to 0.11 in the constant; with R₀ it still gains. The smallest value on the way is the last one (L₀, solutions 3 and 4) or 0.39 to 0.40.

---

## 6. What a proof of a uniform bound needs

> **Theorem 2 [PROVED HERE as an implication].** *Let Z_n be zero-drift solutions, H_n → ∞. Let S_k, k < m_n, be the steps of the linearized flow on the plateau of the core and P_n the remaining window. Let Q_k be the formula cones {ℓ_k(p)² ≥ γ_k‖p‖²_{w_k}}, ‖ℓ_k‖ = 1, modulo V_x. Let S_k⁰ be the steps of the model operator: frozen core with parameter g_n(s), plateau, and exact transition. Assume:*
> *(i) model: for p in the cone k, q⁰ = S_k⁰p satisfies ℓ_{k+1}(q⁰)² ≥ (√γ_{k+1}+μ_k)²‖q⁰‖²;*
> *(ii) background: ‖S_kp−S_k⁰p‖ ≤ η_k‖S_k⁰p‖ on the cone k, with (1+√γ_{k+1})η_k ≤ μ_k, η_k < 1;*
> *(iii) window: P_n maps the last cone into {ℓ₀² ≥ γ^\*‖·‖²}, γ^\* > γ₀, and |ℓ₀(T_np)| ≥ e^{(1+ε)H_n}|ℓ₀(p)| on the first cone.*
> *Then each Z_n has a real simple growing mode modulo V of rate ≥ 1+ε.*
> *Proof.* Put q = S_kp. |ℓ(q)| ≥ |ℓ(q⁰)|−η‖q⁰‖ ≥ (√γ+μ−η)‖q⁰‖ and ‖q‖ ≤ (1+η)‖q⁰‖. So |ℓ(q)|/‖q‖ ≥ (√γ+μ−η)/(1+η) ≥ √γ, since μ−η ≥ η√γ. The steps join, and (iii) gives strict invariance over the half period. Then Theorem 5 of [QJ], with the normalization of ℓ₀ required by [RC]. ∎

| hypothesis | what it needs | status |
|---|---|---|
| **existence of Z_n for H_n → ∞** | – | **OPEN. This is the first hypothesis that has no argument** |
| (ii) background | convergence of (θ, a, B/x, and xh_x) to the frozen core in C⁰(X < A) and to the exact transition outside, and of V_x; rate per unit time o(H^{−2/3}) | NUMERICAL: error 0.35/H in θ and a on X < 2.5. The bound of S_k−S_k⁰ in the weighted norms was not computed |
| (i) model | a margin μ_k per step that is at least c·gap·Δs, gap ~ H^{−2/3}; the formulas err by O(1/H) per unit time | formally true for large H, since 1/H ≪ H^{−2/3}; the remainder of (1.6) is not estimated: OPEN. For solutions 3 to 7 the closing is NUMERICAL for the true steps, and the model steps were not run |
| (i) near the two ends | formulas for a time of order H^{2/3} at each end | OPEN. Weakest part of (i): R₀ errs by 0.25 at 10 % |
| (iii) window | convergence of the window operator; one inequality for the limit | NUMERICAL: 0.96 to 0.92; the convergence is OPEN |
| growth in (iii) | lower bound H of an exponent of about 3.3H | the rates are NUMERICAL; on the plateau Section 2 |

- *Necessary rate of convergence.* A background error ε(H) per unit time is absorbed if ε(H)H^{2/3} → 0. The measured 1/H satisfies this with a factor H^{−1/3} only. At H = 13 this factor is 0.43. So "asymptotically small" is a weak statement at computed periods.
- *Stability estimate for the linear problem.* For the plateau limit operator with Dirichlet condition it is the identity (2.1) of [QP]. For the true core the kernel must be treated with the Robin condition. A version of the identity with the exact core is the identity (3.1) of [QJ] for the pair (R₀,L₀), if L₀KR₀ ≥ 0. I did not test this sign.

---

## 7. Prior work
| source | opened | use |
|---|---|---|
| DLMF 10.20 (Olver) | section read by an extraction tool | uniform expansion of J_ν(νz) in Airy functions, valid on 0 < z < ∞ |
| DLMF 10.21(vii) | the same | expansions of j_{ν,1} and j′_{ν,1}; check of Section 1.3 |
| DLMF 2.8(iii) | the same | simple turning point: comparison equation W″ = (u²ξ+ψ)W with Airy functions; error bounds are referred to Olver's book (not opened) |
| Hewett, "Tangent ray diffraction and the Pekeris caret function", arXiv:1404.6370 | Sections on the creeping field and Appendix A, by an extraction tool | creeping field ~ first zero of Ai along a convex boundary; for a Robin condition ∂φ/∂n = μφ the numbers are the roots of an equation between Ai and Ai′, with the scaling μ = k^{2/3}μ̂. **This is the same transition as (1.7)** |
| Langer; Olver's book; Keller 1956; Babich and Buldyrev | **not opened** | – |
| long-period or high-order discretely self-similar solutions | one web query; no asymptotic description of their modes found in the summaries | the search is small |

The method (boundary layer, Airy function, Robin condition) is standard. **No novelty is claimed.** I did not find the scattering length of a self-similar core in this small search.

## 8. Constants: derived, measured, or chosen
- *Derived (equations or standard functions):* s = 1+g, λ_e, z_e, λ″, κ, δ(g), a, the clock (4.1), the averaging kernel, the amplitude term.
- *Measured on the background:* ρ_c, g, dg/ds (spline fit with tolerance 2·10⁻³), c = 2.08.
- *Computed from one flow:* C (Section 2).
- *Chosen:* ω = ½log(1+X²); offset 1 at the end; floor 10⁻³ and smoothing 0.15 (from [QJ]); start at intrinsic time 0.8; γ = 0.40 and τ = −2 (from [QJ]); reference times of Section 2. The average of g′ was introduced after the version with g′ at one time was lost for solution 7. All five solutions were in view. **There is no held-out solution:** the drift solutions have no plateau of the core with a front at X > 3.2, and the formulas are not defined there.

## 9. Weak points
1. No second reader. Check first: the sign and the size of δ(g) (Section 1.2), since results 1 and 2 rest on it. A second check exists: the eigenvalues of (1.8) on a grid agree with (1.7) within 0.05 and not with the Dirichlet value (example g = 0.4, g′ = −0.01: 2.334, against 2.321 and 2.261).
2. (1.6), (1.7), and (1.9) are formal. (1.9) uses a Dirichlet wall at a position fitted to the eigenvalue of (1.8), and not the Robin condition. It is an interpolation.
3. g is small in the sense of slow variation only at long periods: |g′| ≈ 0.5/H. Five solutions with H from 5.7 to 13; the last one is approximate. Its dg/ds is visibly irregular.
4. L₀, R₀ depend on dg/ds, so a proof needs convergence of the core curve in C¹ and not only in C⁰.
5. The errors in Section 3 use smoothed b. With nodal values the error of L₀ was 0.17 in place of 0.13 (weight I).
6. An additional spline basis near C (width 0.01 to 0.1 in 1−x) lost every chain in the element code, **also the chain with the flow pair b, v**, which [RC] confirms with all grid functions. So I treated this as a defect of that test and replaced it by the independent flow. The cause was not isolated. The lost row of the finer grid for 6A may have the same cause.
7. For solution 3 the constant with axis L₀ falls below its start (0.331 < 0.40). The cycle closes only through the window. So a uniform statement "no loss on the plateau" is not true for short periods.
8. The window is 3.9 long in t. In intrinsic time it contains a part of the front that grows with H (about 0.1H). So for H → ∞ the last time must move with the front (position X of the zero of θ fixed), not stay at τ = −2. Section 5.1 tests a later time.
9. In the limit the core curve may enter g < 0.150, where the discrete rate of Section 1.2 changes the leading term. Not decided.
10. The factor of the far part in front of the front is missing in R₀.

## 10. Files (`plateau_asymptotics/`; run inside with `bash run.sh`, then `bash run_fd.sh`)
`common.py` (states, flow solutions, periodic mode), `corefam.py` (1.4), `scatter.py` (δ(g)), `slow.py` (λ, s, g, dg/ds), `pa_local.py` (1.8), `pa_forms.py` (R₀, L₀, averages, tables), `compare.py` (Section 3), `rates.py`, `ratefix.py`, `asym.py` (Section 2), `coredef.py`, `front.py` (Sections 1.1, 4), `chain.py` (variants of Section 5), `fdchain.py` (independent test). Modules of `quadratic_join/`, `quadratic_passage/`, and `review_quadratic_chain/` are imported without a change. Propagators are cached outside the repository (variable CACHE, about 2 GB). In the logs "L2" is L₀ with the end factor, "L1" without it, "R1" is R₀, "F" the formula weight, "E" weight I, "M0" the version with g′ at one time.

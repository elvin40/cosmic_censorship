# Spectral routes to the growing mode: determinant, singular time, analytic spaces (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement: at every collapse whose tip is not enclosed by trapped surfaces, a smooth growing physical mode exists. In the spherically symmetric Einstein-scalar model, all positivity (cone) arguments stop at one obstacle: while a zero of the background quantity θ passes through the past cone, θ² < 2m/r and a memory term has the wrong sign. This run tests routes to the growing mode that do not use positivity.

**Result.** No route gives a growing mode from hypotheses on the background.
1. *Sign of the determinant at rate 1.* **REFUTED, and it is the parity argument that was refuted before.** The mode E_tr (change of the singular time) splits off as an exact factor. The pairing of E_tr with its adjoint mode, in the normalization of the determinant, equals the determinant of all *other* modes at that point (Theorem 1). So it has no formula in terms of E_tr. Its sign is −, −, +, −, + for solutions 1 to 5, and + for the stable K = 1/3.
2. *Trace formula.* An exact formula exists (Theorem 3). The sum of all shifts of the rates, relative to pure transport, is
 **Σ(λ_j−λ_j⁰) = 3⟨a_C+∫₀¹(aB/x²)dx⟩ > 0.**
 It is proved for time-independent profiles and confirmed numerically for periodic ones. The right side is positive for *every* background, although the memory kernel is negative where θ² < 2m/r. **It does not force a rate above 1:** it holds also for profiles that do not solve the field equation, and a loop with all rates below 1 has a larger sum (7.47) than solution 1 (6.33).
3. *Singular time.* Its derivative is the adjoint mode of E_tr. On an invariant cone it has one sign exactly when *no* rate above 1 exists there (Proposition 4). So this route gives the opposite of what is needed.
4. *Essential spectrum.* It can be removed completely. On functions that are holomorphic near [0,1] the half-period map is nuclear, and its determinant is entire (Theorem 2). This gives access to all multipliers, but no small parameter.
5. *Long periods.* The formal condition J_ν(Z) = 0 gives λ₁ = 1+L[c−2.338(c/2)^{1/3}H^{−2/3}+δ/H], L = log(2+√3). With two fitted numbers it reproduces the four leading rates 2.88 to 3.29 to 0.006. This is a fit and not a derivation.

**Implication:** determinants, traces, and the singular time see the operator structure, which loops without a growing mode share. A proof must still use the field equation of the background inside the cone, at a place that these tools do not reach.
**Verdict: bad for the three routes as sources of a growing mode; good for two exact tools (Theorems 2 and 3); neutral for WCC and SCC.**

One author (AI), no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened, identifier), **NUMERICAL** (double precision or 45 to 75 digits, no enclosure), **HEURISTIC**, **OPEN**, **REFUTED**. Scripts and logs: `spectral_route/`.
[CT] CONE_THEOREM, [CFE] CONE_FROM_EQUATION, [RD] REVIEW_DOMINATION, [CR] CORE_REFLECTION, [PI] PERIODIC_INDEX, [FC] FLOQUET_COUNT, [MC] MODECOUNT.

**Difference to routes that were refuted before, one line each.**
- *Symplectic counting, Krein protection, index in ε:* not used here. No pairing λ ↔ 2−λ and no amplitude family enters a proof.
- *Parity:* the sign argument of route 1 **is** the parity argument (Section 1.3). I stopped it there.
- *Information and flux:* not used.

---

## 1. Route 1a: the determinant on the real axis

**Notation** of [CT] and [CFE]: x = r/r_C, t = −log r_C, h, θ, a, B, κ = ⟨a_C⟩, p = ∂_xδh, V = h_t+xh_x. H = half period with s = −1 for zero drift; H = period with s = +1 for drift. S_C and S₀ are the maps over H with the label fixed at C and at the center, modulo constants.

### 1.1 Multipliers known exactly
| multiplier | rate | valid for |
|---|---|---|
| s·e^{H}, E_tr | 1 | label of the center |
| s·e^{(1−κ)H}, shift V | 1−κ | label of C; it takes the place of E_tr |
| s, time translation (modulo constants) | 0 | both labels, if h is not stationary |
| 1, the constant | 0 | removed here |
| for K = 1/3 only: −4/3, −8/3, −4, each with multiplicity 2 | | NUMERICAL (errors 10⁻⁶ to 2·10⁻³). *If the list is 1 and −4i/3 (i ≥ 1), each of the latter twice, then Theorem 3 gives 5/4 exactly* (Section 2.3) |

No other exact multiplier is known to me. The pulse on C (rate 1) lives on L^p only and is not smooth.

### 1.2 The factor of the coordinate mode
> **Theorem 1 [PROVED HERE].** *Let h be an exact echoing or self-similar background. Let S_g be the map over H for any label that is fixed by a bounded functional g(t) (label of C, of the center, or between). V(H) = sV(0). Then S_gV(0) = z_gV(0), and all S_g induce the same map Ŝ on the quotient by V. So, for |z| above the essential radius, or for all z ≠ 0 on the space of Theorem 2,*
> (1.1) **d_g(z) = (1−z_g/z)·d̂(z), d̂(z) = det(1−Ŝ/z).**
> *In particular (d/dz)d₀ at z_E = s·e^{H} equals d̂(z_E)/z_E. If z_E is simple and ℓ is the adjoint mode with ℓ(E_tr) = 1, this number does not depend on V, ℓ, or E_tr. It depends on Ŝ only.*
> *Proof.* Two generators differ by V⊗G(t), G a bounded functional ([CR], [CFE] Section 1). Both map ℝV into itself, so they induce the same evolution on the quotient. The determinant of an operator with an invariant line is the product of the two determinants. Differentiate (1.1) at z = z_E. ∎

*Check* [NUMERICAL]: d₀/(1−z_E/z) and d_C/(1−z_sh/z) agree to a relative error of 10⁻⁵ to 3·10⁻³ for solutions 1 to 3 and the drift solutions (2·10⁻² for (3,2)). The error is up to 0.2 for solutions 4 and 5, near rate 1, where the maps have norms above 10¹⁰.

**Consequence for the pairing.** ℓ(E_tr) alone has no invariant sign. ℓ is defined up to a factor, and ℓ(E_tr) = 1 is a normalization. The only invariant number is the value (1.1), relative to d(∞) = 1. It is the product of (1−z_j/z_E) over all other multipliers. **So a formula through E_tr is impossible: E_tr drops out.** The rate 1 of E_tr is a consequence of the label. A label between C and the center moves this multiplier and no other.

### 1.3 Values, and comparison with the parity argument
d̂ is real on the real axis and tends to 1 at ±∞. All real multipliers with rate above 1 have the sign s (computed cases). Table: d̂ on the axis of that sign (`realaxis.py`).

| background | N₁ | d̂ at rate 1 | sign | zeros above rate 1 |
|---|---|---|---|---|
| solution 1 (two grids) | 1 | −14.6 | − | 2.674 |
| 2 (two grids) | 3 | −1.29·10⁴ | − | 2.877, 1.761, 1.113 |
| **3** (two grids) | **4** | **+4.6·10⁹** | **+** | 3.092, 2.191, 1.679, 1.128 |
| 4 | 5 | −2.7·10¹⁷ | − | 3.213, 2.44, 2.01, 1.56, 1.20 |
| **5** (s5B) | **6** | **+6·10²⁶** | **+** | 3.289, 2.61, 2.24, 1.84, 1.53, 1.21 |
| (2,1) | 1 | −294 | − | 2.564 |
| **(3,1)** | **2** | +185 | **+** | 2.451, 1.054 |
| (3,2) | 3 | −5.9·10⁸ | − | 2.557, 1.473, 1.183 |
| **(5,1), (6,1)** | **2** | +3.7·10³, +2.0·10³ | **+** | 2.316, 1.309; 2.265, 1.377 |
| **K = 1/3, stable** | 0 | +0.82 | **+** | none |
| loop3 (label C) | 0 | +2.4 (−), +0.47 (+) | + | none |
| loop with both labels below 1 | 0 | +1.5 (−), +0.90 (+) | + | none |
| 28 periodic systems of dimension 4 | 0 | positive on both axes, since all multipliers have rate < 1 (from the logged rates) | + | none |

For a loop the division by the factor of the shift in the script is formal, since V is not a mode there. The factor is positive at rate 1, so the sign is not affected.

- **The sign of d̂ at rate 1 is (−1)^{number of real multipliers above rate 1 on this axis}.** This is the argument of [FC] 3.4.4, PARITY Theorem 1, and [PI] 3.5. **It is the same argument, so route 1a stops here.**
- The sign is + for the stable K = 1/3 and for the unstable solutions 3 and 5. It is forced neither by "untrapped" nor by the interior equation: solutions 1 to 5 have both, and the sign alternates. **REFUTED** as a uniform statement.
- A winding argument on |z| = e^{rH} counts the same number. It needs the argument of d̂ on the circle, and no a priori bound for it is available.

---

## 2. Routes 1b and 3a: analytic functions, traces, and an exact sum

### 2.1 No essential spectrum on holomorphic functions
**(An)** h(t,·) is holomorphic in x in a neighborhood of [0,1], uniformly and continuously in t. *This is a hypothesis.* The stored solutions are consistent with it. I did not prove it from smoothness.

> **Theorem 2 [PROVED HERE; standard facts CITED below].** *Let (An) and (B1) of [CT] hold. There are complex neighborhoods Ω(t) of [0,1], H-periodic, such that S₀ and S_C map the bounded holomorphic functions on Ω into those on a neighborhood of the closure of Ω. So they are nuclear of order 0 and have no essential spectrum. Their nonzero eigenvalues are the multipliers of smooth modes of every rate. d(z) = det(1−S/z) is an entire function of 1/z, and*
> (2.1) d(z) = exp(−Σ_{n≥1} tr(Sⁿ)/(n zⁿ)) for large |z|, *tr Sⁿ = sum of the n-th powers of the multipliers.*
> *Proof.* 1. In the variable p the generator is transport along rays, a local factor, and a memory term ∫₀^xK(t,x,w)p(w)dw with holomorphic K ([CFE] (1.1)). Let X_s be the backward ray map over time s. By [CT] Proposition 1 all backward rays converge to x = 1, uniformly, and the derivative at x = 1 decays like e^{−(1−κ)s}. So |∂_xX_s| ≤ Ce^{−2νs} on [0,1] for some ν > 0.
> 2. Put w(t,x) = sup_{s≥0}e^{νs}|∂_xX_s| ≥ 1. It is bounded and continuous. Let Ω_ε(t) be the union of the discs around x ∈ [0,1] with radius ε/w(t,x). The chain rule gives |∂_xX_s|/w(t,x) ≤ e^{−νs}/w(t−s,X_s). So for small ε, X_s maps Ω_{εe^{νs/2}}(t) into Ω_ε(t−s) (s bounded; iterate for larger s). At x = 0 the rays leave with B(t,0) > 0, so X_s moves the left end inward. At x = 1 it contracts.
> 3. The path of integration from 0 to y can be taken inside Ω_ε(t). So the memory term is bounded on the holomorphic functions on each Ω_ε(t). The Picard series along rays converges and gives the solution on Ω_{εe^{ν(t−t₀)/2}}(t). So S maps into functions on a larger domain.
> 4. The restriction to a smaller domain is nuclear of order 0. Lidskii's formula and (2.1) follow. Holomorphic functions are dense in C^j and W^{j,p}. As in [CT] Proposition 2, step 4, the eigenvalues above the essential radius of W^{j,p} are the same. This radius has the rate ρ_p−j(1−κ) → −∞. The label of C differs by a rank-one term V⊗M with V holomorphic. ∎

*Cited facts.* Bandtlow–Jenkinson, arXiv:0802.1638 (page extraction read, Theorem 5.9 and Section 6): transfer operators Σw_i·f∘φ_i with φ_i(Ω) compactly inside Ω are trace class with exponential decay of the eigenvalues, the determinant is entire, and formula (2.1) holds. *Difference:* they have countably many maps. Here the Picard series is a continuous superposition of such maps, so nuclearity comes from step 3 and not from their theorem. The trace of one term is w(z)/(1−φ′(z)) at the fixed point z (the same source, citing Ruelle; Ruelle's paper not opened).

**Meaning for route 3.** No complex scaling is needed. The rays leave the interval at the center and are repelled from C, so analytic regularity alone removes the continuous spectrum. C^j already lowers its rate by j(1−κ). *What this does not give:* a small parameter. The memory term is not small relative to transport (Section 2.3: the sum of the shifts is 1.25 to 17.8).

### 2.2 Transport alone
Without the memory term the multipliers are explicit: the rates are λ_j⁰ = 2κ−1−j(1−κ), j = 0, 1, 2, …, and the trace is e^{(2κ−1)H}/(1−e^{−(1−κ)H}). All are below 1.

### 2.3 The sum of all shifts
> **Lemma [PROVED HERE].** *For every profile h with regular center, solution or not, the kernel of the memory term of p on the diagonal is K(x,x) = 3(B/x²)[(1+a)θ²−a], and*
> (2.2) **∫₀¹K(x,x)dx = 3[a_C+∫₀¹(aB/x²)dx] = 3[a_C+∫₀¹B_x dx/x] > 0.**
> *Proof.* Differentiate (1.3) of [CT] with the term Vb. On the diagonal the kernel of τ is 1 and those of m and b vanish. The contributions are (aB/x)_x−aB/x² from (aB/x)τ, and 2(1+a)θ²B/x² from m_x = 2θτ/x+…. By x a_x = (1+a)(θ²−a) and xB_x = aB, (aB/x)_x = (B/x²)[(1+a)θ²−2a]. The sum is 3(B/x²)[(1+a)θ²−a] = 3[(aB/x)_x+aB/x²]. Integrate; aB/x vanishes at 0, and B(1) = 1. ∎

**So the memory term is positive on the diagonal in the mean over the cone, at every time and for every background.** The negative zone θ² < 2m/r is always outweighed in this integral.

> **Theorem 3 (trace formula).** *Let h(x) not depend on t (solution or not), be holomorphic near [0,1], with B > x on [0,1) and a_C < 1. Let λ_j be the rates in the label of the center, modulo constants. Then*
> (2.3) **lim_{T→0+}(1/T)Σ_j(e^{λ_jT}−e^{λ_j⁰T}) = 3[a_C+∫₀¹(aB/x²)dx].**
> *If Σ(λ_j−λ_j⁰) converges absolutely, it has this value.* **[PROVED HERE]**
> *For H-periodic h the same with the time mean ⟨·⟩ on the right and λ_j = log|z_j|/H.* **[NUMERICAL; proof OPEN]**

*Proof for the time-independent case.* Let W_T be transport with the local factor. By Theorem 2 (its proof does not use the field equation here) e^{TL} is nuclear and Σe^{λ_jT} is its trace.
1. The Duhamel term with n memory factors is an integral over the times (volume Tⁿ/n!) and over u ∈ [0,1]ⁿ of weighted composition operators f ↦ w_u·f∘ϕ_u, by the substitution (integration variable) = u_i·(upper limit). Each ϕ_u maps Ω compactly into Ω and [0,1] into itself. So it has one fixed point x_u ∈ [0,1], and the trace is w_u(x_u)/(1−ϕ_u′(x_u)).
2. ∂x_u/∂u_n = ∂_{u_n}ϕ/(1−ϕ′), and ∂_{u_n}ϕ is the last upper limit times a derivative of a ray map that is bounded below. The upper limit is also a factor of w_u. So the integral over u_n becomes an integral over x_u of a bounded function, over a set of length ≤ 1. The n-th term is ≤ C(CT)ⁿ/n!.
3. n = 0 gives Σe^{λ_j⁰T}. n = 1 gives T∫₀¹K(x,x)dx+o(T), since for T → 0 the closed path is a short ray and the jump back, and x_u runs over [X_s(0),1]. The terms n ≥ 2 are O(T²). Use (2.2). ∎

*Where a proof for periodic h is missing.* T → 0 has no meaning for a map over a fixed time H. The formal argument uses finite sections in powers of 1−x: the truncated system satisfies Liouville's formula, and its diagonal entries sum to ∫K(x,x)dx. The exchange of the limit with the infinite sum is not proved.

**Checks [NUMERICAL]** (`trace_mp.py`, `trace_mp_long.py`, `trace_periodic_mp.py`; 45 to 75 digits, global polynomials).

| profile | right side of (2.2) | partial sums of λ_j−λ_j⁰ |
|---|---|---|
| h = x | 0.50422 | 0.3241, 0.4038, 0.4433, … 0.50203 (21 rates); the rest of the sum, from the decay j^{−2.8}, is about 0.002 |
| h = 2x | 2.06960 | 0.950, 1.451, 1.688, … 2.0076 (10 rates) |
| **K = 1/3** | **1.25** (14 digits) | with the rates 1 and −4i/3 (twice each): e^T+2/(e^{4T/3}−1)−1/(2sinh(T/3)) = **(5/4)T**+O(T²). *Exact agreement.* The partial sums alternate between 4/3 and 1, so the limit in (2.3) is needed |
| periodic, no solution, H = 1 | 0.63232 | 0.467, 0.509, 0.558, 0.590, 0.596, 0.609, 0.613, 0.617 |
| sign change after H, θ with zeros, H = 1 | 0.76776 | 0.654, 0.725, 0.672, 0.748, 0.723, 0.741 |
| the same, H = 3 | 0.76776 | 0.642, 0.749, 0.665, 0.742, 0.736, 0.733 |
| a second one, H = 2 | 1.94276 | 1.020, 1.606, 1.884 (3 rates converged) |

For h = 2x², 1.5x−3x²+x³, and 0.5x−2x³ the partial sums oscillate over the 4 to 12 converged rates (range −0.44 to 2.12). These three tests are not conclusive.

**Values for the stored backgrounds** (`realaxis.py`):

| solution | 1 | 2 | 3 | 4 | 5 | (2,1) | (3,1) | (3,2) | (5,1) | (6,1) | K = 1/3 | loop3 | loop with both labels below 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sum of shifts | 6.33 | 9.19 | 12.22 | 15.07 | 17.82 | 6.68 | 6.94 | 8.23 | 7.16 | 7.24 | 1.25 | 6.57 | **7.47** |
| N₁ | 1 | 3 | 4 | 5 | 6 | 1 | 2 | 3 | 2 | 2 | 0 | 0 (label C) | **0** |

### 2.4 Does the formula force a rate above 1? No.
- **REFUTED as a sufficient condition [NUMERICAL].** The loop of [CFE] has the sum 7.47, more than solution 1, and all rates below 1 in both labels (largest 0.93 and 0.62). The sum can be distributed over many rates below 1.
- *Quantitatively.* The transport rates have the spacing 1−κ, which is about 2.63/P. To absorb the sum T₁ below rate 1 one needs about √(2T₁/(1−κ)) rates. For solution 5 this is 16. Nothing excludes it.
- *Higher moments do not help.* The coefficients of higher powers of T in the trace are also functionals of the profile on one cone (time-independent case). They hold for profiles that are not solutions. So no finite list of them uses the interior equation. *That no list of them forces growth for periodic solutions is not proved.*
- *The leading rate from traces.* A rate above 1 exists if and only if tr Sⁿ is not O(e^{nH}) [PROVED HERE, from (2.1)]. tr Sⁿ is a sum over closed paths of rays and jumps, and each jump has the sign of K. If K ≥ 0 all terms are positive. This is again positivity, and it fails at the same place, θ² < 2m/r.
- *Comparison with the 28 finite-dimensional systems.* There Liouville's formula reads λ₄ = 2+κ−⟨P_JJ⟩ ([PI] 2.2). ⟨P_JJ⟩ is free. In the true operator the corresponding sum is fixed by the background and positive. So (2.2) is an exact law that these systems have no counterpart of. The loops satisfy it, so it does not suffice.

---

## 3. Route 2: the monotone singular time

> **Proposition 4 [PROVED HERE; inputs [RD] Lemma 1 and [CFE] Proposition 5].** *Let ℓ be the adjoint mode of E_tr on an echoing orbit: ℓ∘S_T = e^Tℓ, ℓ(E_tr) = 1.*
> *(i) A half-space {ℓ₁ ≥ 0} is invariant if and only if ℓ₁ is a left eigenvector with positive multiplier. This holds for {ℓ ≥ 0} on every background, stable or not.*
> *(ii) Let a cone field satisfy (H1), with leading line v. If ℓ has one sign on the cones, then the leading rate is 1. If the leading rate is above 1, then ℓ(v) = 0 and ℓ takes both signs in the interior of each cone.*
> *Proof.* (i) is [CFE] Proposition 5 (i). (ii) v is an interior point. If ℓ ≥ 0 on the cones, the uniform margin of (H1) gives ℓ(v) ≥ ε₁‖ℓ‖‖v‖ at each point of the orbit. With ℓ(S_Tv) = e^Tℓ(v) this gives ‖S_Tv‖ ≤ Ce^T, and the lower bound follows since ℓ is bounded. So the rate is 1. If the rate on an echoing orbit is above 1, then Sv = zv with |z| > e^{H}, and zℓ(v) = ℓ(Sv) = z_Eℓ(v). So ℓ(v) = 0, and v is an interior point. ∎

*Case without a rate ≥ 1 except E_tr.* Then the singular time is Lipschitz near the background, and its derivative is ℓ up to a factor [HEURISTIC; it follows formally from iteration of the flow]. So "the singular time is not Lipschitz at Z" would imply a rate ≥ 1. This restates the problem.

- **The Krein–Rutman theorem on a half-space** gives the eigenvalue of ℓ₁ itself and nothing else. This is the known multiplier e^{H}.
- *Monotonicity in p* ([RD] 3.1) says ℓ ≥ 0 or ℓ ≤ 0 along the cone direction, if the singular time is differentiable. By (ii) this is the stable case. With growth the singular time is not differentiable in this direction, and ℓ gives no sign.
- *Use for route 1:* none. By Theorem 1 the sign in d₀′(z_E) does not depend on ℓ.
- *Final mass of the black hole.* It is ≥ 0, and it is 0 at a solution without a black hole. So where a two-sided derivative exists, it is 0. It gives no functional.
- *Trapped or dispersed near threshold.* The order of outcomes allows an interval of naked amplitudes (R1_CERT 4.2). So the dichotomy gives no multiplier without the assumption that Z is a threshold.

*Values [NUMERICAL]* (`realaxis.py`): density of ℓ in p. K = 1/3: no sign change. Solutions 1 to 4 and the drift solutions: 3 to 9 sign changes, with a ratio of the extreme values of −0.19 to −1.0. The number depends on the grid by 1 for solutions 2 and 3. For solution 5 it is not resolved. ℓ(v) = 0 to 10⁻¹³ or better. This agrees with (ii).

**Verdict for route 2: REFUTED as a source of growth.** One sign of ℓ characterizes the absence of growth in an invariant cone.

---

## 4. Route 3b: expansion for long periods

*Starting point* [MC], formal: on the plateau (a = 1) the perturbation satisfies Y_UV = (3/4)Y. One half period is a boost by the factor 2+√3. The condition at the core is J_ν(Z) = 0 and λ = 1+νL/H, L = log(2+√3). *The small parameter is 1/H*, with ρ_c = e^{−O(H)}.

*Expansion* [HEURISTIC; assumes Z = cH+δ+o(1) and the condition itself]. With the largest zero ν₁ = Z−2.338(Z/2)^{1/3}+O(Z^{−1/3}):
> (4.1) λ₁ = 1+L[c−2.338(c/2)^{1/3}H^{−2/3}+δ/H]+O(H^{−4/3}).

| `longperiod.py` | 2 | 3 | 4 | 5 | 6 (approximate) | 7 (approximate) | limit H → ∞ |
|---|---|---|---|---|---|---|---|
| computed | 2.877 | 3.093 | 3.213 | 3.289 | 3.34 | 3.37 | – |
| Z from the background, no fit | 2.41 | 2.75 | 2.93 | – | – | – | 3.6 to 3.7 ([MC], c = 1.97 to 2.07) |
| fit of (c,δ) to solutions 2 to 5 | 2.880 | 3.087 | 3.211 | 3.294 | 3.354 | 3.402 | 3.89 |
| fit to 4 and 5 only | 2.916 | 3.101 | *3.213* | *3.289* | 3.344 | 3.388 | 3.85 |

- The slow approach H^{−2/3} explains why the rates still increase at solution 7. The fitted c = 2.16 to 2.19 differs from the measured 1.97 to 2.07. So the limit is not determined better than 3.6 to 3.9.
- *What a proof needs:* (a) backgrounds with H → ∞ and their expansion, including Z/H → c; (b) the reflection at the core and the transmission at the front, with their phases; (c) the exchange of limits for the leading multiplier. With (b) and (c), c > 0 gives λ₁ > 1 for large H. **All three are OPEN**, and (a) is existence. [MC] 7.3 records that the first attempt at (b) failed.
- *Theorem 2 helps only with (c):* on holomorphic functions the multipliers are isolated. But the domain of holomorphy shrinks with ρ_c, so the bounds are not uniform in H.
- *Uniformity.* This route covers long periods only, for zero drift.

---

## 5. Conclusion

| route | statement uniform over backgrounds? | missing step | refuted |
|---|---|---|---|
| 1a sign of d at rate 1 | (1.1) is uniform; the sign is not | none: the sign has both values on untrapped solutions | "the sign is forced"; "a formula through E_tr" |
| 1b trace | (2.2) is uniform and positive; (2.3) proved for time-independent profiles | (2.3) for periodic h; a lower bound that uses the field equation | "a positive sum of shifts forces a rate above 1" |
| 2 singular time | Proposition 4 is uniform | – | "one sign of ℓ helps"; it characterizes the case without growth |
| 3a analytic spaces | Theorem 2 is uniform under (An) | no small parameter | "complex scaling is needed" |
| 3b long periods | no: H → ∞ only | (a), (b), (c) of Section 4 | – |

**Common reason.** The determinant, the traces, and ℓ are defined for the operator, and each uniform formula found here holds for loops too, or loses the information on the other modes. The field equation enters only through the exactness of E_tr, and Theorem 1 shows that this exactness puts no condition on the other multipliers.
**Usable results.** (2.2) gives a positive lower bound of the memory term integrated over the cone, also during the passage of a zero of θ. A cone argument needs a bound against the solution p(w), and not on the diagonal. Whether (2.2) can supply the missing lower bound of [CFE], Section 4, is OPEN.

---

## 6. Weak points and search record

1. No second reader. Check first: step 2 of Theorem 2 (the metric near both ends, and the smoothing of w), and step 2 of Theorem 3.
2. (An) is assumed. For merely smooth h Theorem 2 fails as stated. Theorem 1 holds then outside the essential radius of each C^j.
3. The periodic form of (2.3) rests on four test profiles with 3 to 8 converged rates. I did not check it on a stored solution, since the element grids do not resolve the lower rates (they depend on the grid below about −0.5 for solution 1, and below about 0.7 for solution 5).
4. The rates −4i/3 of K = 1/3 are read from the computation for i ≤ 3 and extrapolated to all i. Then the trace gives 5/4 exactly. This supports both and proves neither.
5. The determinant values for solutions 4 and 5 have relative errors up to 0.2 near rate 1. Their signs agree with the number of zeros. One grid each was used for solutions 4, 5 and the drift solutions.
6. (4,1) was not run. The backgrounds of (6,1) and of solutions 6, 7 are not converged (CONE_LONG_PERIOD). The rates of 6 and 7 are taken from that report.
7. For the 28 systems no new integration was made. The rates in `domination/logs/controls_fd.log` were used.
8. The statement on higher moments in 2.4 is an argument by structure, and I computed no second coefficient.
9. No search for a loop with a prescribed larger sum was made; one loop is sufficient for the refutation.

**Prior work** (2027-01-01).
- *Trace and determinant of transfer operators on holomorphic functions:* standard (Ruelle; Mayer; Bandtlow–Jenkinson arXiv:0802.1638, opened as described). Morris, arXiv:1807.09084, uses the same series for the determinant (extracted text searched, theorem not found in readable form).
- *Regularized traces* (Gelfand–Levitan 1953 and successors): arXiv:1210.8097, 1612.02410, 1905.08558 seen in search summaries only. They treat differential operators with boundary conditions. I found no formula for a transport operator with a Volterra term and rays that leave the interval. The search is short, and **no novelty is claimed**.
- *Parity by an Evans function or determinant:* standard; see PARITY Section 2.
- *Spectrum on holomorphic or Gevrey functions for self-similar blowup and resonances:* one web search. The survey arXiv:2310.12016 was seen in the search summary, not opened. The idea to choose regularity so that the essential spectrum moves is known there.
- *Critical collapse:* no trace formula or sum rule was found. Gundlach, gr-qc/9610069 (search summary), computes the spectrum from a determinant. The repository feixukeji/choptuik-fixed-point-floquet (README read) computes the spherical spectrum of solution 1. The part of the README that I read mentions no trace formula.
- *Channels:* seven web searches; arXiv interface, three queries; INSPIRE, one (0 hits); Zenodo, one (first hit unrelated); GitHub, one. *Not opened:* Ruelle, Mayer, Grothendieck, Gelfand–Levitan, Sadovnichii–Podolskii.
- No copy of a paper is stored.

## 7. Files (`spectral_route/`; run inside with `../.venv/bin/python`)
`realaxis.py` (determinants in two labels, adjoint mode, sum of shifts; `run_b.sh` runs the stored solutions and skips finished ones), `trace_static.py` (double precision, first version, few rates converge), `trace_mp.py`, `trace_mp_long.py`, `trace_periodic_mp.py`, `longperiod.py`. `logs/`: same names; `realaxis_a.log` = K = 1/3 and solution 1. Backgrounds are read from `cone_long_period/st/`, `r1_cert/`, `domination/data/`, and `cone_from_equation/data/`.

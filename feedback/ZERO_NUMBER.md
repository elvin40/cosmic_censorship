# Sign-change counts for the linearized flow (2027-01-01)

**Link to WCC/SCC.** Both conjectures need a stability statement; in the spherically symmetric Einstein-scalar model two reviewed criteria reduce it, for a given limit set, to (H1): a strictly invariant cone field for the linearized flow. (H1) is open whenever a zero of θ passes through the past cone. A sign-change count that the linearized flow does not increase would give invariant cones of a different type (sets of functions with at most k sign changes), which do not need a maximum principle for a ratio.

**Result.** The sign-change count does **not** apply.
1. *It increases for every variable tested, on every solution* (NUMERICAL): 21 variables, solutions 1 to 5, the six drift solutions, and three loops. The leading mode is periodic up to a factor and its count is not constant, so the count must increase.
2. *For k ≥ 1 the failure is structural* (Theorem 1, PROVED HERE). For p = ∂_xδh and τ = δθ there are smooth data with at most one sign change whose image has as many sign changes as one wants, at each time at which one explicit number J is not 0. J ≠ 0 for K = 1/3 too. So the zero of θ is not the cause for k ≥ 1. The cause is that the memory term is nonlocal.
3. *For k = 0 (one sign) the failure is the sign of the kernel* next to the diagonal: 3[(1+a)θ²−a] for p, and 2(1+a)θ²−1 for τ. Both are negative at each zero of θ.
4. *In the sup norm of the counted variable no such set satisfies the margin in (H1)*, for any linear flow (Proposition 2, PROVED HERE).
5. *One necessary condition holds.* In solutions 2 to 5, (5,1), and (6,1) the mass response m of the leading mode has no sign change modulo the shift, at all 50 phases tested. The corresponding cone is still not invariant (Proposition 3, PROVED HERE for zero drift; NUMERICAL for drift).

**Implication:** sets of functions with at most k sign changes cannot replace the cones of CENTER_TOOLS. Bounds on narrow perturbations (two-sided bounds) are necessary for these sets too. (H1) stays open.
**Verdict: bad for this route; neutral for WCC and SCC.**

One author (AI), no second reader. Marks: **PROVED HERE** (not refereed), **CITED** (text opened), **NUMERICAL** (double precision, no enclosure), **HEURISTIC**, **OPEN**. Scripts and logs: `zero_number/`.
[CFE] CONE_FROM_EQUATION, [CT] CONE_THEOREM, [FP] FRONT_PASSAGE, [CC] CENTER_TOOLS, [D] DOMINATION, [RD] REVIEW_DOMINATION.

---

## 1. Setting

Notation of [CT] and [CFE]: ψ = δh, τ = ψ−ψ̄, m = δlog(1+a), κ̂ = δκ, N = ∂_x(xm) = 2θτ−am, p = ψ_x, V the shift mode, D = ∂_t−(B−x)∂_x. "Label of the center" means b(t,0) = 0. All statements use this label if nothing else is said. In it a perturbation at radius w changes only radii ≥ w. The singular-time solution is E₁ = e^tV/B(t,0), rate 1.

Z(u) is the number of sign changes of u on (0,1]. ℨ_k(u) = {ψ : Z(u[ψ]) ≤ k}. A positive weight does not change Z.

**Form of the equation.** On a ray that starts at y and is at X(y) after the time s:
> (1.1) u(t₀+s,X(y)) = G(y)u₀(y)+∫₀^yR(y,w)u₀(w)dw, G > 0.

For u = p this follows from [CFE] (1.1): (B/x²)k is bounded, since k = O(xw), so the Picard series converges and R is continuous for w ≤ y. For u = τ it follows from [FP] (2.1) for data with support away from the center.

---

## 2. Numerical test

**Method** (`count.py`). The exact step maps on [0,H] are products of fourth-order steps on the stored backgrounds. 120 samples per half period (full period for drift), 2 to 3 half periods, 4 start phases, 47 data per phase:
- 10 smooth and 8 rough random functions, 7 bumps, 2 functions with p > 0;
- the first three modes, and the leading mode plus 0.1 or 0.01 times 7 others;
- V, xh_x, and E₂ (change of the unit of length).

*Variables (21):* p, τ, ψ−ψ(0), m, N, κ̂, τ±κ̂, δ(θ²−κ²)/2, τ±θm, τ±κm; and p, τ, m, N after subtraction of ℓ(ψ)V, with two functionals ℓ (least squares of τ on τ[V] on (0,1); least squares of N on N[V] in the core, close to [CC] Section 2).

*Count.* Values below a tolerance times the weighted sup norm are dropped. **"Increase" means: the count at tolerance 10⁻² or 10⁻³ at some time is larger than the count at tolerance 10⁻⁶ at an earlier time.** So noise at 10⁻⁶ can hide an increase and cannot create one.

**Table 1** (label of the center; finer grids; `logs/summary.log`).

| background | share of (datum, variable) pairs with an increase, tolerance 10⁻² | count of the leading mode over one half period: p; τ; N; m; κ̂ | count of V: p; τ; N; m |
|---|---|---|---|
| 1 | 0.999 | 1–2; 1–2; 1–3; 0–3; 1–2 | 1–4; 1–2; 1–3; 1–3 |
| 2 | 1.000 | 1–4; 1–2; 1–3; 0–2; 1–2 | 2–5; 1–4; 1–5; 1–4 |
| 3 | 1.000 | 1–4; 0–1; 0–2; 0–2; 1–2 | 2–5; 1–5; 2–5; 1–5 |
| 4 | 1.000 | 0–3; 0–1; 0–2; 0–2; 1–2 | 2–7; 0–5; 2–5; 0–5 |
| 5 | 1.000 | 0–3; 0–1; 0–2; 0–2; 1–2 | 2–7; 0–5; 2–4; 0–4 |
| (2,1) | 1.000 | 1–3; 0–2; 2–4; 0–2; 1–3 | 1–5; 1–4; 2–4; 1–4 |
| (3,1) | 1.000 | 2–6; 0–2; 0–4; 0–2; 1–2 | 3–5; 1–4; 2–5; 1–4 |
| (4,1) | 1.000 | 2–5; 0–2; 0–4; 0–2; 0–3 | 2–5; 1–5; 2–5; 1–4 |
| (5,1) | 1.000 | 2–7; 0–2; 0–4; 0–2; 0–3 | 2–6; 1–5; 2–5; 1–4 |
| (6,1) | 1.000 | 0–7; 0–2; 0–4; 0–2; 0–2 | 2–6; 1–5; 2–5; 1–5 |
| (3,2) | 1.000 | 0–4; 0–2; 0–3; 0–3; 1–2 | 2–6; 1–4; 2–5; 1–4 |
| ½·(solution 1) | 1.000 | 0–2; 0–2; 0–3; 0–2; 0–2 | 2–4; 1–3; 1–4; 1–3 |
| loop3 of [D] | 1.000 | 7–8; 3–5; 1–8; 0–2; 1–3 | 7–10; 2–10; 3–12; 1–5 |
| loop of [CFE] | 1.000 | 4–8; 1–5; 1–6; 0–3; 0–3 | 6–11; 1–6; 2–7; 1–4 |
| K = 1/3 | 0.574 | constant (0) | constant (0) |

- **Answer: the count increases for each of the 21 variables on each background.** For no variable is the count of the leading mode constant, except on K = 1/3.
- *Why the leading mode decides.* After H it returns up to a factor. A count that never increases would be constant on it. The same holds for V. So one mode is enough for the negative statement. Many entries in the second column follow from this, since most data converge to the mode.
- *On K = 1/3* no exact solution gives a contradiction, but random data and narrow data do. For p the share is 0.26.
- *Two grids.* The answers agree in all (datum, variable) pairs at tolerance 10⁻³ for all 17 pairs of grids. The kind of place of the first new zero agrees in 0.93 to 0.99 of the cases for solutions, and in 0.87 to 0.92 for loops.
- *Label of C.* The same outcome for solutions 1, 2, 3, (3,2), (5,1), and the three loops (logs `*_C.log`).

**Where and when** (Table 2; leading mode, start at the stored phase 0; `logs/first.log`; "outermost zero" is that of θ).

| solution, variable | first new sign change | place | state of the front |
|---|---|---|---|
| 1, N | t = 0.125H | enters at x = 1 | θ(C) = −0.01: the front starts at C |
| 1, τ | 0.52H | enters at x = 1 | zero of θ at 0.33 |
| 1, p | 0.98H | enters at x = 1 | zero of θ at 0.029 |
| 1, m | 0.88H | pair at x = 0.076 | zero of θ at 0.081 |
| 2, N; p | 0.10H; 0.12H | enter at x = 1 | θ(C) = −0.03; −0.09 |
| 2, m | 0.68H | pair at x = 0.010 | zero of θ at 0.013 |
| 3, N; p | 0.08H; 0.14H | enter at x = 1 | θ(C) = 0.02; 0.31 |
| 3, m | 0.54H | pair at x = 0.003 | zero of θ at 0.004 |
| (3,2), p | 0.14H | pair at x = 0.78 | no zero of θ in (0,1) |

- For solutions 2 and 3 the counts of N and p of the mode change when the front starts at C. For solution 1 this holds for N. For solutions 4 and 5 they change at other times too, also without a zero of θ in (0,1).
- For solutions 1 to 5 the count of m changes when the zero of θ is in the core, close to this zero.
- New zeros enter at x = 1 or appear as interior pairs. A new zero at the center is seldom first (at most 8 % of the data for solutions 1 to 4, for the variables without quotient).
- C is a ray, so no information enters there. A zero that appears at x = 1 is a true change of the count on (0,1]. The interior pairs of m, and Theorem 1, show that a larger interval [0,X] does not repair the statement.

---

## 3. Why it fails: exact statements

### 3.1 The number J
Take p₀ = bump of mass 1, narrow, next to C. By [CFE] (1.1) with B = 1, x = 1: the mass M of the bump satisfies M′ = a_CM, and the value q just outside satisfies q′ = (2a_C−1)q+k(1,1)M. So q = MJ with
> (3.1) J′ = −(1−a_C)J+c_C, J(t₀) = 0, c = 3[(1+a)θ²−a] for p; c = 2(1+a)θ²−1 for τ.

For τ: next to the bump κ̂ = M/x, m = 2θM/x, k → 0 in 𝒦τ = aτ−κ̂+(1+a)θm−(Tθ)k. The mass and value equations are M′ = M, q′ = a_Cq+c_CM, with the same (3.1). The same computation gives, where θ ≠ 0,
> (3.2) c_N = (1+a)(2θ²+κ²)−1−2a, c_m = (1+a)(θ²+κ²)−κσ/θ².

*Check* (`diag.py`; solution 1, three phases, three widths): the measured values converge to the formulas at first order in the width (p: −1.436 against −1.438; τ: −0.771 against −0.768; N: −0.801 against −0.769 at the smallest width). For m the check holds at the two larger widths to 3 to 15 %. At the smallest width the entry for m is not resolved by the grid.

### 3.2 More than one sign change

> **Theorem 1 [PROVED HERE].** *Let u = p or τ, background smooth, and J(t₀,s) ≠ 0. For every n there is a smooth ψ with Z(u₀) = 1 if J > 0 and Z(u₀) = 0 if J < 0, such that Z(u(t₀+s)) ≥ 2n. The sup norms of u₀ and of the image are bounded independently of n, and the extrema that are counted have a size bounded below.*
> *Proof.* R in (1.1) is continuous near (1,1), and R(1,1) has the sign ε of J. Let R have the sign ε for 1−η ≤ w ≤ y ≤ 1. Let φ ≥ 0 be a fixed bump with integral 1 and support near 1−η/2. Put n narrow bumps of width w and height h, sign −ε, at points y₂ < … < y_{n+1} to the right of supp φ. Take h = 2max|R|/min G, and w → 0. Between the bumps the image is ∫Rφ+O(nhw), with sign ε. At the centers of the bumps it is at most −G h+max|R|+O(nhw) in the direction ε, so the sign is −ε. Each bump that is followed by a gap gives two changes. u₀ has the signs (+,−ε). To remove intervals on which u₀ = 0, add a small smooth function with the same signs. ∎

> **Corollary [PROVED HERE].** *ℨ_k(p) and ℨ_k(τ), k ≥ 1, are not mapped into any ℨ_{k′} at such times. If ℨ_k satisfied the invariance in (H1), then J(t₀,s) = 0 for all s ∈ [τ₀,2τ₀], so c_C = 0 on this time interval.* By (3.1), J = 0 on an interval gives c_C = 0 there. For p this means θ² = 2m/r on C. This is false at a zero of θ_C (c = −3a_C < 0), and for K = 1/3 (c = 11).

- *Long times* (`tail.py`, NUMERICAL): the periodic solution of (3.1) has no zero on any of the 15 backgrounds. For p it is in [−1.33,−1.01] for solution 1, [0.35,2.86] for 2, [2.94,9.30], [5.3,16.3], [7.5,23.5] for 3 to 5, positive for all drift solutions, 16.5 for K = 1/3, negative for the three loops. So Theorem 1 applies at all long times and all phases.
- *Subtraction of ℓ(ψ)V.* If ℓ depends on the core only, nothing changes until the ray from the data reaches the core.
- *Computed example* (`peaks.py`, 6 narrow bumps, 815 nodes, tolerances 0.01 and 0.001):

| background, time | p | τ | N | m |
|---|---|---|---|---|
| K = 1/3, 0.25H (H = 3) | 1 → 12, 12 | 1 → 12, 12 | 1 → 12, 12 | 0 → 12, 14 |
| 1, H | 0 → 13, 13 | 0 → 13, 13 | 0 → 13, 13 | 1 → 12, 12 |
| 2, 0.5H | 1 → 12, 12 | 1 → 12, 12 | 1 → 12, 12 | 1 → 12, 12 |
| 3, H | 1 → 12, 12 | 1 → 12, 12 | 1 → 12, 12 | 1 → 12, 12 |

**Short times, any variable of this type.**
> **Theorem 1′ [PROVED HERE].** *Let Du = cu+∫₀^xK(t,x,w)u(w)dw, c and K continuous for w ≤ x, and K(t₀,x₀,w₀) ≠ 0 for some 0 < w₀ < x₀. Then for each k ≥ 1 there is a smooth u₀ with Z(u₀) = k and Z(u(t)) ≥ k+1 at arbitrarily small t−t₀ > 0. If K(t₀,x₀,w₀) < 0 this holds for k = 0 too.*
> *Proof.* Let K < 0. Take a bump + of mass 1 at w₀ and a small value η > 0 near x₀. At time t₀+s the value near x₀ is η+sK+O(s²) < 0 for η ≪ s ≪ 1. Let K > 0. Take the bump + at w₀, −δ at a point between w₀ and x₀, and −η near x₀, η ≪ s ≪ δ ≪ 1. The signs (+,−,−) become (+,−,+). For larger k add bumps of alternating sign and of small mass to the left of w₀. ∎

*Proposition [PROVED HERE].* The memory term cannot be removed by a change of variable. If u = A(t)ψ, with A and A⁻¹ uniformly bounded, were carried by rays with a factor and no memory, with a transport rate below 1, then |E₁| could not grow like e^t. In the sup norms of τ and p the transport rates are κ_m and 2κ_m−1, both below 1 ([CT] Proposition 1).

*This is the continuous form of a known theorem.* exp(tA) has only nonnegative minors for all t > 0 if and only if A is tridiagonal with nonnegative off-diagonal entries (Schwarz 1970; CITED through Margaliot and Sontag, arXiv:1802.09590, Theorem 6; Theorem 7 there is the time-dependent case). An entry (i,j), |i−j| ≥ 2, of a generator gives a negative second-order minor. A discretization of a Volterra term has all entries below the diagonal.

### 3.3 The averages J alone
Jf = x⁻¹∫₀^xf has the kernel e^{−(s−s′)}1_{s′<s} in s = log x. It does not increase the count: (xJf)_x = f and xJf = 0 at 0, so Rolle's theorem gives Z(Jf) ≤ Z(f) [PROVED HERE]. **But this is a property of the operator J and not of exp(tJ).** The generator J is not local, so Theorem 1′ applies. *Check:* over 20000 vectors J never increases the count; exp(0.05J) increases it by up to 12; (+,−) becomes (+,−,+). So the total positivity of J is of no use for the flow.

### 3.4 Signs of the couplings
As a first-order system the equations are local: 𝒦τ = aτ−κ̂+(1+a)θm−(Tθ)k; Lm = 2θτ−(1+a)m; Lκ̂ = τ−aκ̂−(1+a)κm; Lk = −(1+a)m.
> **Lemma [PROVED HERE].** *The loop τ → m → τ has the gain 2(1+a)θ² ≥ 0, and the loop τ → κ̂ → τ has the gain −1. A change of signs of the variables does not change a loop gain. So where θ ≠ 0 the system is not cooperative after any choice of signs. Two loops pass through τ, so it is also not a single feedback cycle.*

- The sum of the gains is c_τ = 2(1+a)θ²−1. **The term that breaks the sign is −κ̂ in the equation of τ.** It is the reflection term of [FP]. For τ it wins at all times near the center, also for K = 1/3.
- In the variable p the center is harmless (k = O(xw) with positive coefficient, [CFE] Section 1), and the sign is that of θ²−2m/r. So the remark in [CFE] is confirmed: at a zero of θ the diagonal value is −3a.
- The theorems for cyclic and for tridiagonal systems do not apply: they need one cycle, or coupling of neighbors with fixed signs.

### 3.5 One sign (k = 0)
- *Without the shift.* For p a positive bump at a time with θ_C = 0 has negative values outside at once: c = −3a_C. *Check:* solution 1, bump at 0.95, time 0.05: p < 0 at all nodes outside the bump, value −1.13 against −1.18 (formula). For solution 1 J < 0 at all phases, so the cone p ≥ 0 fails for every long time. For solutions 2 and 3 the count of p of the leading mode is ≥ 1 at every phase, so the mode is not in ±{p ≥ 0}. For 4 and 5 it is ≥ 1 at some phases.
- *Modulo the shift, k ≥ 1.* Consider {ψ : Z(u[ψ−cV]) ≤ k for some c}. *At a phase with Z(u[V]) ≤ k, simple zeros, and u[V](0+) ≠ 0 after the weight, this set contains every smooth ψ* (take |c| large) [PROVED HERE]. Then it is not proper. Z(τ[V]) ≤ 1 holds at 62, 34, 24, 20 % of the phases for solutions 2 to 5, and Z(m[V]) ≤ 1 at 54, 36, 20, 12 % (`logs/modshift.log`). So for k ≥ 1 it is not a cone for τ and m. For p and solutions 2 to 5 this argument needs k ≥ 2.
- *Modulo the shift, k = 0.* The minimum over c of the count of the leading mode:

| variable | share of phases with minimum 0: solutions 2, 3, 4, 5 | (3,2), (5,1), (6,1) |
|---|---|---|
| p | 0, 0, 0.22, 0.36 | 0.40, 0.36, 0.46 |
| τ | 0.02, 0.28, 0.44, 0.50 | 0.52, 0.70, 0.72 |
| N | 0, 0.20, 0.36, 0.46 | 0.50, 0.62, 0.66 |
| **m** | **1, 1, 1, 1** | 0.96, **1, 1** |

So C_m = {ψ : m[ψ−cV] ≥ 0 on (0,1] for some c} is the only candidate that contains the leading mode at all phases. This agrees with [FP] Section 2.

> **Proposition 3 [PROVED HERE].** *Let θ_C(t₁)θ_C(t₂) < 0, t₁ < t₂, and let m[V](t₂,·) take both signs on (0,1]. Then S(t₂,t₁) does not map C_m(t₁) into C_m(t₂), nor into −C_m(t₂) if both signs of the data are used.*
> *Proof.* Let m₀ = g((x−y)/w) ≥ 0 be a bump of height 1, y near C, θ(t₁) ≠ 0 on its support. τ₀ = (Lm₀+(1+a)m₀)/(2θ) is smooth, and ∫|m₀|dx = O(w). To leading order in w, κ̂ = m/(2θ), and both equal the transported primitive of τ, which keeps its sign. So at t₂, m = −h g̃+O(w), h > 0, near X(y), and m = O(w) elsewhere. If m−cm[V] ≥ 0 at the bump, then −cm[V](X(y)) ≥ h−O(w), so |c| ≥ h′ > 0. At a point where m[V] has the other sign, m−cm[V] ≤ −h′|m[V]|+O(w) < 0. For −C_m use data without the change of sign: at a time t₂ the images of data of the core and of the bump have different signs; the set of data C_m(t₁) is connected, so an invariant choice of one sign would be needed. ∎

*The clause on −C_m is only sketched.* The first statement is complete.
- *Drift.* θ_C has one sign for (2,1) to (6,1), so Proposition 3 does not apply. The computation (`mcone.py`: bumps m ≥ 0 at 16 places and 4 phases) gives images far outside C_m. After one full period 24 of 52, 27 of 56, 29 of 60, 27 of 59, and 27 of 58 bumps for (2,1) to (6,1) have a violation above 0.01, the largest between 0.47 and 0.95 (relative size of the negative part, minimum over c). The bumps start inside, at places where θ changes sign later.
- *Zero drift and (3,2):* the same computation confirms the failure for solutions 1 to 5 and (3,2): 28 to 38 of 51 to 62 bumps after the time H.
- *K = 1/3:* no violation. This is empty, because m[V] > 0 on (0,1], so C_m contains every smooth ψ.
- *Meaning after a full period:* the image is close to a multiple β of the leading mode, and β has both signs on C_m. So C_m fails for all longer times too [HEURISTIC, from the numbers].

### 3.6 The margin in (H1)
> **Proposition 2 [PROVED HERE].** *Let u be the counted variable, k ≥ 1, and ‖ψ‖ = sup_{[0,1]}|u|. For no linear flow does ℨ_k(u) satisfy (H1), that is ‖S_τD‖ ≥ c₁‖D‖ and S_τD+E ∈ ℨ_k for all ‖E‖ ≤ ε₁‖S_τD‖.*
> *Proof.* If u[S_τD] vanishes at a point x₀, a small E with many oscillations near x₀ gives more than k sign changes. So |u| > 0 on [0,1] for every image. ℨ_k contains the plane spanned by u = 1 and u = x. Its image contains a nonzero element that vanishes at x = 1. Contradiction. This is written for u = p. For u = τ every image vanishes at x = 0, so the contradiction is immediate. ∎

For parabolic equations the interior is taken in a C¹ norm, and the smoothing of the flow gives the entry. Here narrow data stay narrow, so a C¹ norm does not help (Theorem 1).

---

## 4. The theorem for cones of rank k+1, and its hypotheses

**Statement.** A cone of rank r is a closed set C with λC = C for λ ≠ 0 that contains an r-dimensional subspace and meets some subspace of codimension r only in 0.
- *Fusco and Oliva* (finite dimension; statement CITED through Lian and Wang, arXiv:1507.00427, introduction): if A(C∖0) ⊂ int C, then X = E⊕F, invariant, dim E = r, E ⊂ int C ∪ 0, F∩C = 0, and the spectrum on F is smaller in modulus than on E. The same source says that Krasnoselskii, Lifshits, and Sobolev have the Banach-space version.
- *Tereščák* (skew-product semiflow; CITED as Lemma 2.2 of Zhou, arXiv:2210.08156): compact operators T(t,z), norm continuous in (t,z), and each v ∈ C∖0 has a neighborhood that is mapped into C∖0. Then there is a continuous exponentially separated splitting of dimension r. Zhou's Section 4 uses it with the sets "zero number ≤ i−1" for scalar parabolic equations with small nonlocal perturbations.
- *Lian and Wang*, Theorem 1 (CITED): separable Banach space, injective operators, contracting family of solid r-cones; gives a measurable dominated splitting.

| hypothesis | here |
|---|---|
| the set is mapped into its interior | **fails** for each k ≥ 1 (Theorem 1), so all these theorems are empty here |
| compact operators | fails: the transport part has essential rate κ_m in the sup norm of τ |
| norm continuity in the base point | fails: rays depend on z ([D] 3.4) |
| injectivity | fails: perturbations can vanish after a finite time ([D] 3.4) |

**Would it give (H1)?** Not alone. The conclusion is a dominated bundle of rank k+1. (H1) implies a leading *line* with orientation ([RD] Lemma 1 (ii)). A rank k+1 ≥ 2 bundle can contain a complex pair of leading multipliers. To pass to a line one needs the case k = 0 as well, that is, a one-sided cone.

---

## 5. Controls

- **K = 1/3.** k ≥ 0 holds for p, so the cone p ≥ 0 is invariant ([CFE] Theorem 4), and the count of p from 0 stays 0. **For k = 1 the count increases** (1 → 12 above). So the case k ≥ 1 fails on the background that has the best sign. For τ the case k = 0 also fails, since c_τ < 0 near the center.
- **Loops** (½·(solution 1); loop3 of [D]; `loopb_-1` of [CFE]). They fail like the solutions, on two grids. J < 0 for p at all phases, as for solution 1. So the failure does not depend on the interior equation and does not depend on the size of the leading rate.

## 6. Conclusion

**The sign-change count does not apply.** *First counterexamples:*
- *Proved:* variable p, each background with a zero of θ_C, at the time of this zero: a bump p ≥ 0 near C (count 0) has negative values outside it at once (3.5).
- *Numerical, leading mode:* variable N, solution 1, t = 0.125H, when the zero of θ is at C: one sign change enters at x = 1.
- *Numerical, interior:* variable m, solution 1, t = 0.88H, x = 0.076, when the zero of θ is at x = 0.081: a pair appears.
- *For k ≥ 1, without a zero of θ:* variable p, K = 1/3: 1 → 12.

No named variable with a named condition was found. Only k = 0 for p under k ≥ 0 survives, which is the class (P) of [CFE] and not new.

**What a replacement must have.** By Theorem 1 a set that is invariant must bound narrow perturbations in size, not only in number of sign changes. The cones of [CC] do this.

## 7. Weak points

1. No second reader. Check first: (1.1) for p with R continuous up to (1,1); (3.2); the first part of Proposition 3.
2. The clause on −C_m in Proposition 3 and the statement for longer times are not proved.
3. Theorem 1 is proved for p and τ. For N and m only short times follow from (3.2) and Theorem 1′ for data next to C at times with θ_C ≠ 0; long times are numerical. For the other combinations (τ±κ̂, τ±θm, and so on) the statement is numerical. A combination with a coefficient from the background that I did not test is covered only if its equation has the form in Theorem 1′.
4. The start of data in the sup norm of p corresponds to C¹ in h. Theorem 1 uses large second derivatives. A set that contains bounds on them is a different object and was not tested.
5. Counts use nodes of a spectral grid. The tolerance rule is one-sided. The place of the first new zero depends on the grid in up to 7 % of the cases for solutions.
6. The number 21 of variables is a choice. The count of the leading mode was computed in the label of the center and, for eight backgrounds, in the label of C.
7. The minimum over c in Section 3.5 uses about 400 values of c per phase, so it is an upper bound of the true minimum. The value 0 is therefore safe; positive values can be too large.
8. The loops satisfy the laws on C only to about 1 %.

## 8. Prior work

*Opened (text extraction, parts read):* Margaliot and Sontag, arXiv:1802.09590 (Theorems 3, 6, 7); Lian and Wang, arXiv:1507.00427 (introduction, Section 2); Zhou, arXiv:2210.08156 (Section 2.1, definition (4.8)).
*Seen in search summaries only:* Lou, arXiv:1809.00309 (parabolic, boundary conditions); Mallet-Paret and Sell 1996 (delay systems with one feedback cycle and fixed signs); Cheng and Zhou, arXiv:2510.07702; Poláčik and Tereščák 1993 (abstract: compact, strongly positive).
*Not opened:* Fusco–Oliva, Krasnoselskii–Lifshits–Sobolev, Tereščák, Matano, Angenent, Mallet-Paret–Smith, Smillie, Schwarz, Karlin. Statements on them are second-hand as marked.
*Search:* six web searches. No text on a sign-change count for transport equations with a memory term was found. This is a limited search. Theorem 1′ is close to Schwarz's theorem, and **no novelty is claimed**. No copy of a paper is stored.

## 9. Files (`zero_number/`; run inside with `../.venv/bin/python`)
`count.py` (Section 2), `run.sh`, `summary.py`, `first.py` (tables), `tail.py` (J), `diag.py` (3.1, 3.3, 3.5), `peaks.py` (Theorem 1), `modshift.py`, `mcone.py` (3.5); `state.py`, `kern13.py` (copies from `cone_from_equation/`). `logs/`: same names. `res/`: counts. Backgrounds are read from `cone_long_period/st/`, `center_tools/st/`, `domination/data/`, `cone_from_equation/data/`.

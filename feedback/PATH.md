# The path of interiors with central field sφ_c (2026-12-29)

Model: spherically symmetric Einstein–massless scalar field, Ric = 2 dφ dφ. One author, no second reader. Scripts and logs: `path/`.
Labels: PROVED (argument in this file, given the cited files), PROVED UNDER ASSUMPTIONS, NUMERICAL ONLY (floating point), REFUTED (by proof or numerically, as stated).
Target: assumption (A1) of ECHOING2.md 2.1 for the path s ↦ interior with central field sφ_c.

## 1. Results

1.1 **Notation.** u = proper time at the center, O at u = 0, U = −log(−u). An ingoing ray has the label v = the time at which it reaches the center; V = −log(−v), l = V − U. C is the ray v = 0. R = r/abs(u), R_C = its value on C. h = ∂_r(rφ), θ = h − φ, β = ∂_u(rφ)/∂_u r. ν = −∂_u r, λ = ∂_v r. a = μ/(1−μ), κ = 1 + a. σ = log r along an outgoing cone, t = −log r along an ingoing ray. So φ_σ = θ, and ζ := φ_t = φ − β. ⟨·⟩ = mean over one period in t on C. φ_c is C³ and periodic in U with period P. **M = half of (max φ_c − min φ_c).** D = sup abs(dφ_c/dU). For alternating φ_c, M = max abs(φ_c). For the central field sφ_c, M is replaced by sM.

| no. | statement | label |
|---|---|---|
| 1.2 | O and the label of C do not change with s. Only the radius of C changes. | PROVED (2.2) |
| 1.3 | **Maximum principle.** At a point (u,v), the values h, φ, and β lie between the minimum and the maximum of φ_c on the central segment [u,v]. | PROVED (3.1) |
| 1.4 | **No trapping, for any amplitude.** a ≤ sup θ² ≤ 4M². So sup μ_s ≤ 4s²M²/(1+4s²M²) < 1. The bound increases with s. | PROVED (3.2) |
| 1.5 | The only possible failure before C is r → ∞ at a finite label v. A second possible failure is r = ∞ on C itself. | PROVED (3.3) |
| 1.6 | If sM < 1, neither failure occurs. The interior exists up to C, R_C is bounded, and ⟨a⟩ ≤ s²M² < 1. | PROVED (3.4) |
| 1.7 | The same Δ: sφ_c gives an exactly periodic interior with period P, and an alternating one if φ_c alternates. | PROVED (2.3) |
| 1.8 | Continuity in s holds near every s at which R_C < ∞ and ⟨a⟩ < 1. This includes C and an endpoint that is smooth at C. | PROVED (4.1) |
| 1.9 | **Path theorem.** The path satisfies (A1) for 0 < s < 1/M. It satisfies (A1) up to s = 1 if (G) of 5.2 holds. | PROVED; the second part UNDER ASSUMPTION (G) |
| 1.10 | "μ_s ≤ μ_1 at each point", at fixed (U,V) or at fixed (U, r/r_C). | REFUTED numerically (6.2) |
| 1.11 | The linearized half-period map is norm continuous in s. | REFUTED (PROVED, 4.3). It is strongly continuous, its compact part is norm continuous, and this is sufficient for ECHOING2.md 2.2 |
| 1.12 | The path is continuous at s = 1 in C¹ of h up to C. | REFUTED if the rough coefficient is not zero for s < 1, which is NUMERICAL (4.4) |

1.13 **Plain meaning.** Scaling the central field down never creates a trapped sphere. This holds for any central field, because h, φ, and β are averages of central values. What is not proved for large amplitude is that the past cone keeps a finite radius. The threshold solution has M = 2.187. So for it the theorem is unconditional for s < 0.457, and the interval 0.457 ≤ s < 1 depends on (G).

## 2. The characteristic problem from the center

2.1 **Equations.** Normalize ν = λ = 1/2 at the center. With g = 2ν/(1−μ) and ḡ = 2ν:
- (2.1) on an outgoing cone: φ_σ = h − φ, (log κ)_σ = θ² − a, (log ν)_σ = a, β_σ = a(φ − β).
- (2.2) on an ingoing ray: h_t = a(h − φ), φ_t = φ − β = ζ, (log κ)_t = a − ζ², (log λ)_t = −a.
- Data: h = φ = β = φ_c(u) and a = 0 at the center.
- As integral equations for (h, λ): r = ∫_u^v λ dv′, φ = r^{−1}∫hλ dv′, log g = ∫θ²λ dv′/r, ḡ = r^{−1}∫gλ dv′, k = (g − ḡ)/(2r), h = φ_c(v) − ∫_u^v kθ du′, λ = ½exp ∫_u^v k du′.
- So the solution at (u,v) depends only on φ_c on [u,v]. Also λ ≥ 1/2, ν ≥ 1/2, and r ≥ (v−u)/2.

2.2 **The free boundary.** The labels u and v are central times. The domain {u ≤ v < 0} is therefore fixed. O is the end of the central line, and C is the limit v → 0, for every s. The function r_C(u) = lim_{v→0} r(u,v) is part of the solution. The limit exists in (0, ∞], because r increases in v. By scaling and periodicity it is finite for all u or for none. "The interior up to C exists" means:
- 2.2.1 the solution exists for all finite l (failure types (1.1) and (1.2) of the task), and
- 2.2.2 r_C < ∞ (failure type (1.3)).

2.3 **Periodicity.** The solution is unique (3.3). The scaling u → e^{−P}u maps a solution to a solution. So a periodic φ_c gives a periodic interior, and φ → −φ gives alternation. The period does not change with s. What changes: R_C, the coordinate t along C (its period stays P), ⟨a_s⟩, and the exponent ⟨a_s⟩/(1−⟨a_s⟩) at C.

## 3. Bounds

3.1 **Maximum principle [PROVED].** Let h, φ be a regular solution on a closed triangle {u₀ ≤ u ≤ v ≤ v₀}.
- φ(u,v) is the average of h(u,·) in r, by its definition. By (2.2), h(u,v) = e^{−A}φ_c(v) + ∫a φ e^{−(A′)}dt′ along the ray v, with A = ∫a dt to the center and A′ the part between the two points. The weights are ≥ 0 and have sum 1. A is finite, so e^{−A} > 0.
- Let m be the maximum of φ_c on [u₀,v₀], and let h have its maximum m′ at (u,v). Then φ ≤ m′ everywhere, so m′ ≤ e^{−A}m + (1−e^{−A})m′. So m′ ≤ m. The minimum is the same.
- By (2.1), β(u,v) is a weighted average of φ_c(u) and of φ on the cone. So it has the same bounds. ∎
- Consequences: abs(θ) ≤ 2M, abs(ζ) ≤ 2M. After a shift of φ by a constant, abs(h), abs(φ), abs(β) ≤ M.

3.2 **Mass bound [PROVED].** On an outgoing cone a = 0 at the center and a_σ = κ(θ² − a). So a cannot exceed sup θ² ≤ 4M². ∎
- Independent bound: arXiv:2612.33501, Proposition 3.3 (../papers/gemini/TWO_PREPRINTS.md 2.4), gives 1 − μ ≥ g_* on every regular closed triangle, with g_* universal and very small. I rederived its proof for zero charge. So sup μ_s ≤ 1 − g_* also holds for every M. 3.2 is shorter, and its constant is explicit.

3.3 **Existence for finite l, and the only failure [PROVED].**
- Start: in a strip v − u ≤ c·abs(u), c = c(M,D) small, use the norms sup abs(h − φ_c(v))/(v−u) and sup abs(λ). There θ = O(l), g − 1 = O(l²), and k = O(l). The map in 2.1 is a contraction for small c.
- Continuation: suppose that the solution exists for v − u < L(u). Away from the center r ≥ (v−u)/2, so k is a Lipschitz function of (h,λ). The new parts of all integrals have length ≤ η. So the step η depends only on bounds of h, θ, a, g, λ, and r.
- h, θ, and a are bounded by 3.1 and 3.2. Near the center a = O(r²). If r stays bounded on compact sets of l, then log ν = log ½ + ∫a dσ and log λ = log ½ + ∫a dt are bounded, and also g = 2νκ. So the solution continues. The only failure is r → ∞ at finite l. ∎
- The same contraction gives uniqueness, C^k dependence on φ_c in C^k, and continuous dependence on s, uniformly on compact sets of l.

3.4 **Theorem 1 [PROVED].** Let M < 1. Then the interior exists up to C, and
 (3.1) R ≤ R* := [½·4^{M²}·exp(D²/2 + M²)]^{1/(1−M²)}, (3.2) ⟨a⟩ ≤ M², (3.3) 2λ ≤ C(M,D)e^{M²(V−U)}, (3.4) R_C − R(U,V) ≤ C(M,D)e^{−(1−M²)(V−U)}.
Proof. Shift φ so that abs(h), abs(φ), abs(β) ≤ M.
- 3.4.1 *Two exact identities.* θ² = h² − φ² − (φ²)_σ on outgoing cones, and ζ² = β² − φ² + (φ²)_t on ingoing rays. (Insert φ_σ = h − φ and φ_t = φ − β.) So ∫θ²dσ ≤ M²(Δσ + 1), and ∫ζ²dt ≤ M²(Δt + 1).
- 3.4.2 *Center.* For r ≤ abs(u)/4: v − u ≤ 2r, so abs(v) ≥ abs(u)/2, and 3.1 gives abs(θ) ≤ 4DR. This part contributes at most D²/2 to log g = ∫θ²dσ.
- 3.4.3 So ν = ḡ/2 ≤ g/2 ≤ ½exp(D²/2 + M²)·(4R)^{M²} for R ≥ 1/4.
- 3.4.4 On an ingoing ray dR/dU = R − ν. If R > R*, then R − ν > 0, because M² < 1. So R increases for all later U and the ray does not reach the center. But every ray v < 0 reaches it. This proves (3.1) for all l. By 3.3 the solution exists for all l, and R_C ≤ R*.
- 3.4.5 On an ingoing ray, ∫a dt = ∫ζ²dt + Δlog κ ≤ M²(Δt+1) + log(1+4M²), by (2.2). The part r ≤ abs(v)/4 contributes at most D²/2. The rest has Δt ≤ V − U + log(4R*). This gives (3.3). On C it gives (3.2).
- 3.4.6 r_C − r = ∫_v^0 λ dv′. Insert (3.3). ∎
- 3.4.7 If M ≥ 1, step 3.4.4 fails: the bound for ν grows at least linearly in R. **This is the first failing step.** The loss is in 3.4.1. The estimate uses the mean of h² only and drops the mean of φ².
- 3.4.8 On C, exactly: ⟨a⟩ = ⟨ζ²⟩ = ⟨β²⟩ − ⟨φ²⟩.

## 4. Continuity in s

4.1 **Theorem 2 [PROVED].** Let the interior for s₀ have R_C < ∞ and ⟨a⟩ < 1. Then for s near s₀ the same holds. R_C, a on C, and ⟨a⟩ are continuous at s₀, and R → R_C as l → ∞ exponentially, uniformly in s near s₀.
Proof.
- 4.1.1 For s₀: a and log ν are Lipschitz in σ, with constants from 3.1 and 3.2. R_U = R − ν is bounded, so R_C is Lipschitz in U. R → R_C is monotone, so it is uniform (Dini).
- 4.1.2 Choose ℓ large. By 3.3, the solution for s is close to that for s₀ on l ≤ ℓ. Let 𝒟 = R_s(U,V) − R_{C,s₀}(U) for l ≥ ℓ. While abs(𝒟) ≤ η, 4.1.1 gives
 (4.1) 𝒟_U = (1 − b)𝒟 + O(η)abs(𝒟) + o(1), b = aν/R on C for s₀, where o(1) → 0 as ℓ → ∞ and s → s₀.
- 4.1.3 On C, dt = (ν/R)dU, so the mean of b in U is ⟨a⟩ < 1. So (4.1) contracts in the direction of decreasing U, which is the direction of increasing l along a ray. Hence abs(𝒟) ≤ C·abs(𝒟 at l = ℓ) + o(1) < η. The bound closes for all l. 3.3 excludes a failure at finite l.
- 4.1.4 So R_{C,s} is finite and close to R_{C,s₀}. The mean of a on rays is ≤ ⟨a_{s₀}⟩ + O(η) < 1. This gives λe^{−(V−U)} ≤ Ce^{−δ(V−U)}, and the exponential convergence. ∎
- Smoothness or roughness at C is not used.

4.2 **(A1) for the path [PROVED on every compact set of s on which Theorem 2 applies].** Use x = r/r_C, ξ = −log(1−x), w = h_ξ, and the equation w_t = (1−ρ)w_ξ + aw + 𝓔 (INEQUALITY.md 2.3).
- 4.2.1 θ is bounded up to C. So p − a, ρ − a, ∂_ξp, and ρ_ξ are O(e^{−ξ}), and 𝓔 = O(e^{−ξ})(1 + abs(w)). At the center w is a bounded multiple of φ_c′. Integrate along rays from the center: w is bounded. Differentiate once and twice: w_ξ and w_ξξ are bounded, because φ_c is C³. The constants are uniform in s.
- 4.2.2 1 − μ ≥ 1/(1+4M²). The background is continuous on compact sets of ξ, and ⟨a_s⟩ is continuous. So (A1) holds.
- 4.2.3 (A2) also holds: abs(w), abs(w_ξ) ≤ Cs for small s, because all sources are linear in (θ, w) with bounded coefficients. ⟨a_s⟩/s² tends to a positive number if φ_c is not constant (ECHOING.md 2.7.3).

4.3 **The linearized half-period map.** Space of ECHOING2.md 2.1: Y = {ẇ continuous, e^{−δξ}ẇ → 0}, norm sup e^{−δξ}abs(ẇ), ẇ = ∂_ξδh.
- 4.3.1 Write ẇ_t = (transport and local terms) + 𝓝ẇ. Then 𝒫 = 𝒯 + 𝒦, with 𝒦 = ∫𝒯(H,τ)𝓝(τ)𝒫(τ,0)dτ, up to the reflection. 𝓝 contains θ̇ = x^{−1}∫(1−e^{−ξ′})ẇ dξ′ times factors O(e^{−ξ}), and ȧ and ρ̇ times w and w_ξ. No term of 𝓝 contains ẇ at a point. So the images are bounded and equicontinuous on compact sets of ξ, and bounded for large ξ, where the weight is small. The compactness claim 2.2.1 of ECHOING2.md is correct for this class, also at s = 1.
- 4.3.2 **Gap in ECHOING2.md 2.2.3, repaired.** "𝒦_s is norm continuous" does not follow from strong continuity of 𝒫_s(τ,0), which stands on the right of a compact operator. Repair: 𝓝_s𝒯_s(τ,0) is an integral operator with an integrable kernel. Change the variable to the initial label of the ray. The kernel then depends on s continuously in L¹ with the weight. So 𝓝_s𝒯_s is norm continuous. 𝓝_s𝒫_s solves the Volterra equation X = 𝓝𝒯 + ∫𝓝𝒯X, so it is norm continuous too. Then 𝒦_s = ∫𝒯_s(𝓝_s𝒫_s) is norm continuous, because 𝒯_s is strongly continuous and 𝓝_s𝒫_s is compact and norm continuous. PROVED.
- 4.3.3 𝒫_s itself is not norm continuous, if the rays change with s: a narrow bump and its shifted copy have distance of order 1 in Y. The argument with (z − 𝒯_s)^{−1}𝒦_s does not need it.
- 4.3.4 *Essential part.* The essential spectral radius on Y is at most exp((⟨a_s⟩ + δ(1−⟨a_s⟩))H). This bound is continuous in s, also at s = 1.

4.4 **The endpoint s = 1.**
- 4.4.1 w_s → w_1 and ∂_ξw_s → ∂_ξw_1 in the norm of Y. This follows from compact convergence and uniform bounds. So the family is continuous where the theorem needs it.
- 4.4.2 It is not continuous in C¹. h_x = e^ξw. For s = 1, w ~ e^{−ξ}. For s < 1, w ~ c_s e^{−⟨a_s⟩ξ} times a periodic factor. If c_s ≠ 0, h_x is unbounded. A nonzero value is seen in the rough interiors of ECHOING.md 4.1.2, NUMERICAL ONLY.
- 4.4.3 In C^α of δh the transport rate is ⟨a⟩ − α(1−⟨a⟩). It is continuous in s for fixed α. But the flow is bounded on C^α only if θ is in C^α, so α ≤ ⟨a_s⟩/(1−⟨a_s⟩). Then the rate is ≥ 0. A space with a negative essential rate exists only at s = 1, so such a space cannot be used on the path.
- 4.4.4 The symmetry with rate 1 − ⟨a_1⟩ is an isolated multiplier of 𝒫_1 in Y if 1 − ⟨a_1⟩ > ⟨a_1⟩ + δ. By 4.3 a multiplier near it exists for s < 1 close to 1. It is then not a symmetry. ECHOING2.md 2.4 sees this one (0.47 at s = 0.98). The barrier c(s) must be above it. This agrees with c(1) > 1 − ⟨a_1⟩.

## 5. The theorem and the gap

5.1 **Theorem 3 [PROVED].** Let φ_c be C³, periodic, and not constant. For 0 < s < 1/M, the central field sφ_c generates a unique periodic interior up to C. The path is continuous in the sense of 4.2 and 4.3. So on any [s₀, s₁] with s₁ < 1/M, (A1) of ECHOING2.md 2.1 holds, and (A2) holds at s₀ for small s₀.
- If M < 1, this includes s = 1. Then ECHOING2.md 2.2 needs only (A3) and (A4). I do not know whether an alternating interior with M < 1 can be smooth at C. The only known smooth one has M = 2.187.

5.2 **Theorem 4 [PROVED UNDER ASSUMPTION (G)].** Let φ_c generate an interior up to C with R_C < ∞ and ⟨a⟩ < 1. Assume
 **(G) on every interval (0, s′) ⊂ (0,1) on which the interiors exist up to C, R_C stays bounded; and no interior of the path has ⟨a_s⟩ = 1.**
Then Theorem 3 holds on (0,1].
Proof. Let s* be the supremum of the s for which all s′ ≤ s have R_C < ∞ and ⟨a⟩ < 1. s* > 0 by Theorem 1. Suppose s* < 1, or s* = 1 without continuity there. R_C is bounded for s < s*, so r is bounded on compact sets of l, and by 3.3 the solution for s* exists for all l. By r_{s*} = lim r_s it has R_C < ∞. Then ⟨a⟩ ≤ 1 by FEEDBACK.md 5.4 (Lemma B; its hypothesis at C follows from abs(θ) ≤ 2M). ⟨a⟩ ≠ 1 by (G). So Theorem 2 applies at s* and extends the interval. ∎

5.3 **Remaining gap, one statement.** *For sM ≥ 1, prove that R_C(s) stays bounded and that ⟨a_s⟩ = ⟨β²⟩ − ⟨φ²⟩ on C does not reach 1, for the interiors with central field sφ_c, 0 < s < 1.*
- For one given φ_c this is a finite computation in principle: Theorem 2 gives an open neighborhood of each s, and [1/(2M), 1] is compact. No interval arithmetic was done here.
- The hypothesis that s = 1 is a good interior does not help so far, because no comparison in s holds (6.2).

5.4 **Attempts to remove M < 1.**
- 5.4.1 Self-similar failure is excluded [PROVED]. Suppose that near a corner (u₁,v₁) with r = ∞ the solution is homothetic, with scaling vector b₁∂_σ + b₂∂_t, b₁ − b₂ = 1, and that both null lines through the corner are regular. Put φ → φ + k per unit of scaling. With b = −b₂ ∈ [0,1]: a = (1−b)θ² + bζ² and k = (1−b)θ − bζ. The regular values are θ = −1/k, ζ = −k on the ingoing line and θ = k, ζ = 1/k on the outgoing line. In between, θ_σ = (b/(1−b))(aθ − ζ). At θ = 0, ζ = −k/b, so θ_σ has the sign of k. So θ cannot change from the sign of k to the opposite sign, which is necessary. ∎ Periodic or irregular corners are not excluded.
- 5.4.2 Comparison function. If there is ω(φ,a), bounded on the values allowed by 3.1 and 3.2, with
 (ω_t)_σ + (a−1)ω_t ≥ a − 1 + c for some c > 0,
 then Z = r^αe^{αω}, α small, satisfies Z_uv ≥ 0 away from the center. That would exclude r → ∞ at finite l for this M. A linear program with spline functions finds a candidate for M = 0.8 (c = 0.29 in the program, at least 0.19 on 200,000 test points). For M = 1.0 the program value is 0.03, but the test points violate the inequality, so this case is undecided. It finds none for M = 1.2, 1.6, and 2.2: the best c is −0.05 to −0.11, −0.22, and −0.33 to −0.35. NUMERICAL ONLY; the basis is finite, and some larger programs did not finish. So this method appears to stop near M = 1 too.

## 6. Monotonicity in s

6.1 **Small s [PROVED].** μ_s = s²μ^{(2)} + O(s⁴), with μ^{(2)} the mean of θ² on the cone for the flat solution with central field φ_c. The solution is differentiable in s. If φ_c is not constant on any interval, μ^{(2)} > 0 on C. So on C, μ_s increases with s for small s.

6.2 **Finite s: false.** Threshold central function, 480 and 960 nodes per period, with the same results:
- 6.2.1 μ increases with s at all grid points up to s = 0.76. At s = 0.80, dμ/ds on C is between −0.057 and +0.144. At s = 1 it is between −0.19 and +0.14.
- 6.2.2 Comparison of s = 0.9 and s = 1: μ is lower at s = 1 by up to 0.018 at fixed (U,V), and by up to 0.026 at fixed (U, r/r_C) (x = 0.59, where μ is 0.43). In the second case this occurs on 32 % of the grid points.
- 6.2.3 ⟨a_s⟩ has a maximum 0.396 near s = 0.85, and 0.386 at s = 1. So the order also fails for the mean over t on C.
- 6.2.4 The other 8 central functions show no decrease above 1e−4 for s ≤ 1 (differences of s by 0.1).
- 6.2.5 sup μ_s increases in s ≤ 1 in all 9 families. It is not monotone for larger s: the threshold function gives 0.5475 at s = 1.5 and 0.5466 at s = 2.
- 6.2.6 Reason. (2.1) for a is monotone in θ². But θ is a difference of averages, and larger a moves the averaging of h toward nearer points of the ray. So θ can decrease.
- 6.2.7 The quantity that is ordered in s is the bound itself: the range of (h, φ, β) is at most s times the range of φ_c (1.3), and this gives 1.4.

## 7. Numerical tests

7.1 Threshold central function (`s1_480.log`, `s1_960.log`):

| s | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 | 0.7 | 0.8 | 0.9 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|
| sM | 0.219 | 0.437 | 0.656 | 0.875 | 1.093 | 1.312 | 1.531 | 1.749 | 1.968 | 2.187 |
| sup μ | 0.019 | 0.070 | 0.146 | 0.232 | 0.316 | 0.390 | 0.448 | 0.490 | 0.517 | 0.533 |
| bound 1.4 | 0.161 | 0.433 | 0.633 | 0.754 | 0.827 | 0.873 | 0.904 | 0.925 | 0.939 | 0.950 |
| ⟨a⟩ | 0.013 | 0.052 | 0.112 | 0.186 | 0.264 | 0.331 | 0.375 | 0.394 | 0.394 | 0.386 |
| max R_C | 0.503 | 0.513 | 0.532 | 0.562 | 0.611 | 0.687 | 0.804 | 0.979 | 1.225 | 1.561 |

7.2 Nine families in total: threshold; the random functions 4, 7, 11, 20, 22, 35 of `echoing/`; 1.8cos with period 4P₀; cos with period P₀/2 (P₀ = 3.4454). All 90 interiors exist up to l = 40. max abs(h)/M = 1.00000 and max abs(β)/M ≤ 1.00000. sup a / sup θ² ≤ 0.704. R_C increases with s in each family.
7.3 Larger multiples (`s2.log`), 7 families, M up to 6: R_C is finite in all of them, up to 972, and grows about like an exponential in M. ⟨a⟩ ≤ 0.75 and sup μ ≤ 0.564. For period 3P₀ (triangle wave) ⟨a⟩ is 0.75, and R is converged only to 6 % at half the range of l. So (G) looks true, and long periods are the worst cases.
7.4 Identities (`checks.log`, 960 nodes): threshold ⟨a⟩ = 0.38615, ⟨ζ²⟩ = 0.38615, ⟨β²⟩ − ⟨φ²⟩ = 0.38614. The identity for θ² holds to 3e−6. The bound R* is finite but very large (1.8e37 at sM = 0.98, where R_C = 0.58).

## 8. Not checked

- 8.1 No second reader. Read first: 3.1, 3.4.4, 4.1.2, and 4.3.2.
- 8.2 The contraction in 3.3 and the derivative bounds in 4.2.1 are written briefly, without constants.
- 8.3 No interval arithmetic. (G) for the threshold function is supported by samples of s only.
- 8.4 The threshold central field comes from a tuned run, not from an exact solution.
- 8.5 Whether 3.1 is known. It is short, and I made no literature search. Christodoulou's papers on this problem are the first place to look.
- 8.6 5.4.1 was not tested numerically.
- 8.7 (A3), the barrier, was not studied here.

## 9. Files (`path/`, run with `../.venv/bin/python`)

s1.py n (7.1, 7.2, 6.2.2), s2.py (7.3, 6.2.5), checks.py (7.4, 6.2.1), lp.py and lp2.py (5.4.2; the results for M = 0.8 and 1.0 come from lp.py, whose output was not saved).
